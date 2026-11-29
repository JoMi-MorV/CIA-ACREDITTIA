-- RF-MET-01: conservar términos contratados y registrar el estado comercial
-- necesario para calcular el NRR por cohorte.

BEGIN;
SET LOCAL app.is_admin = 'true';

ALTER TABLE suscripciones
  ADD COLUMN IF NOT EXISTS precio_contratado numeric(12,2),
  ADD COLUMN IF NOT EXISTS moneda_contratada text,
  ADD COLUMN IF NOT EXISTS periodo_contratado text;

UPDATE suscripciones s
   SET precio_contratado = p.precio,
       moneda_contratada = p.moneda,
       periodo_contratado = p.periodo
  FROM planes p
 WHERE p.id = s.plan_id
   AND (s.precio_contratado IS NULL
        OR s.moneda_contratada IS NULL
        OR s.periodo_contratado IS NULL);

ALTER TABLE suscripciones
  ALTER COLUMN precio_contratado SET NOT NULL,
  ALTER COLUMN moneda_contratada SET NOT NULL,
  ALTER COLUMN periodo_contratado SET NOT NULL;
ALTER TABLE suscripciones
  DROP CONSTRAINT IF EXISTS ck_suscripciones_precio_contratado,
  DROP CONSTRAINT IF EXISTS ck_suscripciones_periodo_contratado;
ALTER TABLE suscripciones
  ADD CONSTRAINT ck_suscripciones_precio_contratado
    CHECK (precio_contratado >= 0),
  ADD CONSTRAINT ck_suscripciones_periodo_contratado
    CHECK (periodo_contratado IN ('mensual', 'anual'));

ALTER TABLE ops_ajustes_negocio
  ADD COLUMN IF NOT EXISTS historial_suscripciones_desde date;
ALTER TABLE ops_ajustes_negocio
  ALTER COLUMN historial_suscripciones_desde SET DEFAULT
    ((date_trunc('month', now() AT TIME ZONE 'America/Santiago')
      + interval '1 month')::date);
UPDATE ops_ajustes_negocio
   SET historial_suscripciones_desde =
       (date_trunc('month', now() AT TIME ZONE 'America/Santiago')
        + interval '1 month')::date
 WHERE historial_suscripciones_desde IS NULL;
ALTER TABLE ops_ajustes_negocio
  ALTER COLUMN historial_suscripciones_desde SET NOT NULL;

CREATE TABLE IF NOT EXISTS suscripcion_eventos (
  id                  bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  suscripcion_id      uuid NOT NULL REFERENCES suscripciones(id) ON DELETE CASCADE,
  company_id          uuid NOT NULL REFERENCES companies(id) ON DELETE CASCADE,
  plan_id             uuid NOT NULL REFERENCES planes(id) ON DELETE RESTRICT,
  estado              suscripcion_estado NOT NULL,
  precio_contratado   numeric(12,2) NOT NULL,
  moneda_contratada   text NOT NULL,
  periodo_contratado  text NOT NULL,
  evento              text NOT NULL CHECK (
    evento IN ('baseline', 'alta', 'cambio_plan', 'cambio_estado',
               'cambio_plan_estado', 'cambio_precio')
  ),
  origen              text NOT NULL DEFAULT 'api'
    CHECK (origen IN ('api', 'webhook', 'seed_demo', 'migracion')),
  source_key          text UNIQUE,
  ocurrido_at         timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT ck_suscripcion_evento_precio CHECK (precio_contratado >= 0),
  CONSTRAINT ck_suscripcion_evento_periodo
    CHECK (periodo_contratado IN ('mensual', 'anual'))
);

CREATE INDEX IF NOT EXISTS ix_suscripcion_eventos_cohorte
  ON suscripcion_eventos (suscripcion_id, ocurrido_at DESC, id DESC);
CREATE INDEX IF NOT EXISTS ix_suscripcion_eventos_company
  ON suscripcion_eventos (company_id, ocurrido_at DESC);
CREATE INDEX IF NOT EXISTS ix_suscripcion_eventos_plan
  ON suscripcion_eventos (plan_id);

ALTER TABLE suscripcion_eventos ENABLE ROW LEVEL SECURITY;
ALTER TABLE suscripcion_eventos FORCE ROW LEVEL SECURITY;
DROP POLICY IF EXISTS p_suscripcion_eventos_admin ON suscripcion_eventos;
CREATE POLICY p_suscripcion_eventos_admin ON suscripcion_eventos
  FOR SELECT USING (app_is_admin());
DROP POLICY IF EXISTS p_suscripcion_eventos_owner_insert ON suscripcion_eventos;
CREATE POLICY p_suscripcion_eventos_owner_insert ON suscripcion_eventos
  FOR INSERT WITH CHECK (current_user = 'acredittia_owner');

REVOKE ALL ON suscripcion_eventos FROM PUBLIC;
REVOKE INSERT, UPDATE, DELETE ON suscripcion_eventos FROM acredittia_app;
GRANT SELECT ON suscripcion_eventos TO acredittia_app;
GRANT SELECT, INSERT ON suscripcion_eventos TO acredittia_owner;
GRANT USAGE, SELECT ON SEQUENCE suscripcion_eventos_id_seq TO acredittia_owner;

INSERT INTO suscripcion_eventos (
  suscripcion_id, company_id, plan_id, estado,
  precio_contratado, moneda_contratada, periodo_contratado,
  evento, origen, source_key
)
SELECT s.id, s.company_id, s.plan_id, s.estado,
       s.precio_contratado, s.moneda_contratada, s.periodo_contratado,
       'baseline', 'migracion', 'migration-v26:' || s.id::text
  FROM suscripciones s
ON CONFLICT (source_key) DO NOTHING;

CREATE OR REPLACE FUNCTION fn_suscripcion_precio_contratado()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = pg_catalog, public
AS $$
BEGIN
  IF TG_OP = 'INSERT' THEN
    SELECT p.precio, p.moneda, p.periodo
      INTO NEW.precio_contratado, NEW.moneda_contratada,
           NEW.periodo_contratado
      FROM public.planes p
     WHERE p.id = NEW.plan_id;
    IF NOT FOUND THEN
      RAISE EXCEPTION 'PLAN_INEXISTENTE';
    END IF;
  ELSIF NEW.plan_id IS DISTINCT FROM OLD.plan_id THEN
    SELECT p.precio, p.moneda, p.periodo
      INTO NEW.precio_contratado, NEW.moneda_contratada,
           NEW.periodo_contratado
      FROM public.planes p
     WHERE p.id = NEW.plan_id;
    IF NOT FOUND THEN
      RAISE EXCEPTION 'PLAN_INEXISTENTE';
    END IF;
  END IF;
  RETURN NEW;
END
$$;

DROP TRIGGER IF EXISTS trg_suscripcion_precio_contratado ON suscripciones;
CREATE TRIGGER trg_suscripcion_precio_contratado
  BEFORE INSERT OR UPDATE OF plan_id ON suscripciones
  FOR EACH ROW EXECUTE FUNCTION fn_suscripcion_precio_contratado();

CREATE OR REPLACE FUNCTION fn_registrar_suscripcion_evento()
RETURNS trigger
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = pg_catalog, public
AS $$
DECLARE
  v_evento text;
  v_origen text;
  v_source_key text;
BEGIN
  IF TG_OP = 'INSERT' THEN
    v_evento := 'alta';
  ELSIF NEW.plan_id IS DISTINCT FROM OLD.plan_id
        AND NEW.estado IS DISTINCT FROM OLD.estado THEN
    v_evento := 'cambio_plan_estado';
  ELSIF NEW.plan_id IS DISTINCT FROM OLD.plan_id THEN
    v_evento := 'cambio_plan';
  ELSIF NEW.estado IS DISTINCT FROM OLD.estado THEN
    v_evento := 'cambio_estado';
  ELSIF NEW.precio_contratado IS DISTINCT FROM OLD.precio_contratado
        OR NEW.moneda_contratada IS DISTINCT FROM OLD.moneda_contratada
        OR NEW.periodo_contratado IS DISTINCT FROM OLD.periodo_contratado THEN
    v_evento := 'cambio_precio';
  ELSE
    RETURN NEW;
  END IF;

  v_origen := COALESCE(
    NULLIF(current_setting('app.suscripcion_evento_origen', true), ''),
    'api'
  );
  v_source_key := NULLIF(
    current_setting('app.suscripcion_evento_source_key', true), ''
  );

  INSERT INTO public.suscripcion_eventos (
    suscripcion_id, company_id, plan_id, estado,
    precio_contratado, moneda_contratada, periodo_contratado,
    evento, origen, source_key
  )
  VALUES (
    NEW.id, NEW.company_id, NEW.plan_id, NEW.estado,
    NEW.precio_contratado, NEW.moneda_contratada, NEW.periodo_contratado,
    v_evento, v_origen, v_source_key
  );
  RETURN NEW;
END
$$;

ALTER FUNCTION fn_registrar_suscripcion_evento() OWNER TO acredittia_owner;
REVOKE ALL ON FUNCTION fn_registrar_suscripcion_evento() FROM PUBLIC;

DROP TRIGGER IF EXISTS trg_suscripcion_evento ON suscripciones;
CREATE TRIGGER trg_suscripcion_evento
  AFTER INSERT OR UPDATE OF plan_id, estado, precio_contratado,
    moneda_contratada, periodo_contratado
  ON suscripciones
  FOR EACH ROW EXECUTE FUNCTION fn_registrar_suscripcion_evento();

CREATE OR REPLACE FUNCTION ops_mrr_actual(p_valor_uf numeric)
RETURNS numeric
LANGUAGE sql STABLE AS $$
  SELECT COALESCE(sum(ops_precio_a_mrr_clp(
    s.precio_contratado, s.moneda_contratada,
    s.periodo_contratado, p_valor_uf)), 0)
    FROM suscripciones s
   WHERE s.estado = 'activa';
$$;

CREATE OR REPLACE FUNCTION ops_nrr_metricas(p_mes date, p_valor_uf numeric)
RETURNS TABLE (
  mrr_expansion_clp numeric,
  mrr_contraccion_clp numeric,
  mrr_perdido_clp numeric,
  nrr_pct numeric
)
LANGUAGE plpgsql STABLE AS $$
DECLARE
  v_inicio timestamptz := date_trunc('month', p_mes::timestamp)
                           AT TIME ZONE 'America/Santiago';
  v_fin timestamptz := (date_trunc('month', p_mes::timestamp)
                        + interval '1 month')
                       AT TIME ZONE 'America/Santiago';
  v_historial_desde date;
BEGIN
  SELECT historial_suscripciones_desde
    INTO v_historial_desde
    FROM ops_ajustes_negocio
   WHERE id = true;

  IF v_historial_desde IS NULL
     OR date_trunc('month', p_mes)::date < v_historial_desde THEN
    RETURN QUERY SELECT 0::numeric, 0::numeric, 0::numeric, NULL::numeric;
    RETURN;
  END IF;

  RETURN QUERY
  WITH apertura AS (
    SELECT DISTINCT ON (e.suscripcion_id)
           e.suscripcion_id, e.estado, e.precio_contratado,
           e.moneda_contratada, e.periodo_contratado
      FROM suscripcion_eventos e
     WHERE e.ocurrido_at < v_inicio
     ORDER BY e.suscripcion_id, e.ocurrido_at DESC, e.id DESC
  ),
  cierre AS (
    SELECT DISTINCT ON (e.suscripcion_id)
           e.suscripcion_id, e.estado, e.precio_contratado,
           e.moneda_contratada, e.periodo_contratado
      FROM suscripcion_eventos e
     WHERE e.ocurrido_at < v_fin
     ORDER BY e.suscripcion_id, e.ocurrido_at DESC, e.id DESC
  ),
  cohorte AS (
    SELECT ops_precio_a_mrr_clp(
             a.precio_contratado, a.moneda_contratada,
             a.periodo_contratado, p_valor_uf) AS mrr_inicio,
           CASE WHEN c.estado = 'activa' THEN ops_precio_a_mrr_clp(
             c.precio_contratado, c.moneda_contratada,
             c.periodo_contratado, p_valor_uf) ELSE 0 END AS mrr_fin
      FROM apertura a
      JOIN cierre c USING (suscripcion_id)
     WHERE a.estado = 'activa'
  )
  SELECT COALESCE(sum(mrr_fin - mrr_inicio)
                    FILTER (WHERE mrr_fin > mrr_inicio), 0),
         COALESCE(sum(mrr_fin - mrr_inicio)
                    FILTER (WHERE mrr_fin > 0 AND mrr_fin < mrr_inicio), 0),
         COALESCE(sum(mrr_fin - mrr_inicio)
                    FILTER (WHERE mrr_fin = 0), 0),
         CASE WHEN sum(mrr_inicio) > 0
              THEN round(100.0 * sum(mrr_fin) / sum(mrr_inicio), 2)
         END
    FROM cohorte;
END
$$;

CREATE OR REPLACE FUNCTION ops_calc_metricas(p_mes date, p_valor_uf numeric)
RETURNS metricas_mensuales
LANGUAGE plpgsql STABLE AS $$
DECLARE
  v_ini  date := date_trunc('month', p_mes)::date;
  v_fin  date := (date_trunc('month', p_mes) + interval '1 month')::date;
  r      metricas_mensuales;
  prev   metricas_mensuales;
  puente record;
BEGIN
  IF v_ini > current_date THEN
    RAISE EXCEPTION 'MES_FUTURO: no se pueden calcular métricas de %', v_ini;
  END IF;

  SELECT * INTO prev FROM metricas_mensuales
   WHERE mes = (v_ini - interval '1 month')::date;

  r.mes      := v_ini;
  r.valor_uf := p_valor_uf;
  r.mrr_clp  := ops_mrr_actual(p_valor_uf);

  SELECT count(*) INTO r.clientes_activos
    FROM companies c
    JOIN suscripciones s ON s.company_id = c.id
   WHERE c.status = 'approved'
     AND (s.estado = 'activa'
          OR (s.estado = 'trial'
              AND COALESCE(s.trial_hasta, current_date) >= current_date));

  SELECT count(*) INTO r.altas
    FROM suscripciones WHERE created_at >= v_ini AND created_at < v_fin;

  SELECT count(*) INTO r.bajas
    FROM suscripciones
   WHERE estado = 'cancelada' AND updated_at >= v_ini AND updated_at < v_fin;

  SELECT COALESCE(sum(ops_precio_a_mrr_clp(
           s.precio_contratado, s.moneda_contratada,
           s.periodo_contratado, p_valor_uf)), 0)
    INTO r.mrr_nuevos_clp
    FROM suscripciones s
   WHERE s.estado = 'activa'
     AND s.created_at >= v_ini AND s.created_at < v_fin;

  SELECT * INTO puente FROM ops_nrr_metricas(v_ini, p_valor_uf);
  r.mrr_expansion_clp   := puente.mrr_expansion_clp;
  r.mrr_contraccion_clp := puente.mrr_contraccion_clp;
  r.mrr_perdido_clp     := puente.mrr_perdido_clp;
  r.nrr_pct             := puente.nrr_pct;

  SELECT COALESCE(sum(f.usuarios), 0), COALESCE(sum(f.activos), 0)
    INTO r.usuarios_totales, r.usuarios_activos
    FROM ops_usuarios_por_empresa(30) f;

  IF prev.mes IS NOT NULL AND prev.clientes_activos > 0 THEN
    r.churn_clientes_pct := round(100.0 * r.bajas / prev.clientes_activos, 2);
  END IF;
  IF prev.mes IS NOT NULL AND prev.mrr_clp > 0 THEN
    r.churn_ingresos_pct := round(-100.0 * (r.mrr_perdido_clp
                                  + r.mrr_contraccion_clp) / prev.mrr_clp, 2);
  END IF;

  r.cerrado      := false;
  r.calculado_at := now();
  RETURN r;
END $$;

CREATE OR REPLACE FUNCTION ops_calc_metricas_plan(p_mes date, p_valor_uf numeric)
RETURNS SETOF metricas_mensuales_plan
LANGUAGE sql STABLE AS $$
  WITH usuarios AS (
    SELECT s.plan_id, count(u.id) AS usuarios
      FROM suscripciones s
      JOIN companies c ON c.id = s.company_id AND c.status = 'approved'
      LEFT JOIN users u ON u.company_id = s.company_id
                       AND u.role <> 'admin' AND u.status = 'approved' AND u.activo
     WHERE s.estado = 'activa'
        OR (s.estado = 'trial'
            AND COALESCE(s.trial_hasta, current_date) >= current_date)
     GROUP BY s.plan_id
  ),
  bajas AS (
    SELECT s.plan_id, count(*) AS bajas
      FROM suscripciones s
     WHERE s.estado = 'cancelada'
       AND s.updated_at >= date_trunc('month', p_mes)
       AND s.updated_at <  date_trunc('month', p_mes) + interval '1 month'
     GROUP BY s.plan_id
  )
  SELECT date_trunc('month', p_mes)::date,
         p.id,
         count(s.id) FILTER (
           WHERE c.status = 'approved'
             AND (s.estado = 'activa'
                  OR (s.estado = 'trial'
                      AND COALESCE(s.trial_hasta, current_date) >= current_date))
         )::integer,
         COALESCE(max(u.usuarios), 0)::integer,
         COALESCE(sum(ops_precio_a_mrr_clp(
           s.precio_contratado, s.moneda_contratada,
           s.periodo_contratado, p_valor_uf))
           FILTER (WHERE c.status = 'approved' AND s.estado = 'activa'), 0),
         CASE WHEN count(s.id) FILTER (
                    WHERE c.status = 'approved'
                      AND (s.estado = 'activa'
                           OR (s.estado = 'trial'
                               AND COALESCE(s.trial_hasta, current_date) >= current_date))
                  ) > 0
              THEN round(100.0 * COALESCE(max(b.bajas), 0)
                         / count(s.id) FILTER (
                             WHERE c.status = 'approved'
                               AND (s.estado = 'activa'
                                    OR (s.estado = 'trial'
                                        AND COALESCE(s.trial_hasta, current_date) >= current_date))
                           ), 2)
         END,
         NULL::numeric(6,2)
    FROM planes p
    LEFT JOIN suscripciones s ON s.plan_id = p.id
    LEFT JOIN companies c ON c.id = s.company_id
    LEFT JOIN usuarios u ON u.plan_id = p.id
    LEFT JOIN bajas b ON b.plan_id = p.id
   GROUP BY p.id, p.precio
  HAVING count(s.id) > 0
   ORDER BY max(p.precio);
$$;

INSERT INTO app_schema_migrations (version) VALUES (26)
ON CONFLICT DO NOTHING;

COMMIT;
