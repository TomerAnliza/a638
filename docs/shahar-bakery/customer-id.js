const STORAGE_KEY = 'shahar_bakery_customer_id';
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
let memoryId;

export function getCustomerIdentity() {
  try {
    const saved = window.localStorage.getItem(STORAGE_KEY);
    if (saved && UUID.test(saved)) {
      memoryId = saved;
      return { id: saved, persistent: true };
    }
    memoryId ??= crypto.randomUUID();
    window.localStorage.setItem(STORAGE_KEY, memoryId);
    return { id: memoryId, persistent: true };
  } catch {
    // Storage can be blocked by browser settings; keep chat usable in this tab.
    memoryId ??= crypto.randomUUID();
    return { id: memoryId, persistent: false };
  }
}
