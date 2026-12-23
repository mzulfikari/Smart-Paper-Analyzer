import api from "./api";

/**
 * Read every page from a Django REST Framework paginated endpoint.
 * The API remains the source of truth; this helper only follows its next links.
 */
export async function fetchAllPages(endpoint, { pageSize = 100, maxPages = 1000 } = {}) {
  const items = [];
  let nextUrl = endpoint;
  let firstRequest = true;
  let pageCount = 0;

  while (nextUrl && pageCount < maxPages) {
    const response = await api.get(nextUrl, firstRequest ? { params: { page_size: pageSize } } : undefined);
    const payload = response.data;

    if (Array.isArray(payload)) {
      items.push(...payload);
      break;
    }

    if (!Array.isArray(payload?.results)) {
      throw new Error("ساختار پاسخ صفحه‌بندی API معتبر نیست.");
    }

    items.push(...payload.results);
    nextUrl = payload.next;
    firstRequest = false;
    pageCount += 1;
  }

  if (nextUrl) {
    throw new Error("دریافت همه صفحات به سقف ایمنی درخواست‌ها رسید.");
  }

  return items;
}
