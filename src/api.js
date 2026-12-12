/* Same-origin API. Tokens exist only in memory, never in browser storage. */
(function (root) {
  'use strict';
  let token = null, generation = 0, expiresTimer;
  function clear() {
    token = null;
    generation++;
    clearTimeout(expiresTimer);
    root.dispatchEvent(new Event('fintrack:logout'));
  }
  function authenticate(result) {
    clearTimeout(expiresTimer);
    token = result.access_token;
    generation++;
    expiresTimer = setTimeout(clear, result.expires_in * 1000);
  }
  async function request(path, options = {}) {
    const epoch = generation;
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 15000);
    try {
      const response = await fetch('/api/v1' + path, {
        ...options, signal: controller.signal,
        headers: {'Content-Type': 'application/json', ...(token ? {Authorization: 'Bearer ' + token} : {})},
      });
      if (epoch !== generation) throw new Error('Sessão alterada. Entre novamente.');
      const data = response.status === 204 ? null : await response.json();
      if (!response.ok) {
        if (response.status === 401 && token) clear();
        const fields = (data?.error?.details || []).map(d => d.field).join(', ');
        throw new Error((data?.error?.message || 'Não foi possível concluir a operação.') + (fields ? ' Campos: ' + fields : ''));
      }
      return data;
    } catch (error) {
      if (error.name === 'AbortError') throw new Error('Tempo esgotado. Confira os dados antes de repetir a operação.');
      throw error;
    } finally {
      clearTimeout(timeout);
    }
  }
  async function all(path) {
    const items = [];
    let page;
    do {
      page = await request(path + (path.includes('?') ? '&' : '?') + 'limit=100&offset=' + items.length);
      items.push(...page.items);
    } while (page.items.length && items.length < page.total);
    return items;
  }
  root.FinTrackApi = {request, all, authenticate, clear, authenticated: () => !!token};
})(window);
