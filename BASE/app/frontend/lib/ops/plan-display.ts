export type PlanCatalogEntry = {
  plan_id: string;
  plan: string;
};

export type PlanDisplayGroup<T extends PlanCatalogEntry> = {
  key: string;
  label: string;
  items: T[];
};

export function agruparPlanesBasicos<T extends PlanCatalogEntry>(
  items: readonly T[],
): PlanDisplayGroup<T>[] {
  const groups = new Map<string, PlanDisplayGroup<T>>();

  for (const item of items) {
    const nombre = item.plan.trim();
    const claveNormalizada = nombre
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLocaleLowerCase("es-CL");
    const esBasico = claveNormalizada === "basico";
    const key = esBasico ? "basico" : `plan:${item.plan_id}`;
    const group = groups.get(key);

    if (group) {
      group.items.push(item);
    } else {
      groups.set(key, {
        key,
        label: esBasico ? "Básico" : nombre,
        items: [item],
      });
    }
  }

  return Array.from(groups.values());
}
