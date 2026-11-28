/* Regras compartilhadas pelo navegador e pelos testes Node.js. */
(function (root) {
  'use strict';
  const API_URL = 'https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL';
  function totals(transactions) {
    const cents = type => transactions.filter(t => t.tipo === type)
      .reduce((sum, t) => sum + Math.round(Number(t.val) * 100), 0);
    const rec = cents('receita'), dep = cents('despesa');
    return { rec: rec / 100, dep: dep / 100, sal: (rec - dep) / 100 };
  }
  function validateTransaction({ desc, val, tipo }) {
    return {
      tipo: ['receita', 'despesa'].includes(tipo) ? '' : 'Selecione o tipo.',
      desc: typeof desc === 'string' && desc.trim() ? '' : 'Informe uma descrição.',
      val: Number.isFinite(val) && val > 0 ? '' : 'Valor inválido.'
    };
  }
  async function loadRates(fetcher = globalThis.fetch) {
    const response = await fetcher(API_URL, { signal: AbortSignal.timeout(10000) });
    if (!response.ok) throw new Error('HTTP ' + response.status);
    const data = await response.json();
    const rates = {};
    for (const [code, name, flag] of [['USD', 'Dólar', '🇺🇸'], ['EUR', 'Euro', '🇪🇺'], ['BTC', 'Bitcoin', '₿']]) {
      const raw = data?.[code + 'BRL'];
      const rate = { code, name, flag };
      for (const [field, source] of [['bid', 'bid'], ['ask', 'ask'], ['high', 'high'], ['low', 'low'], ['pct', 'pctChange']]) {
        const value = raw?.[source];
        const number = typeof value === 'number' || (typeof value === 'string' && value.trim()) ? Number(value) : NaN;
        if (!Number.isFinite(number) || (field !== 'pct' && number <= 0)) throw new Error('Cotação inválida: ' + code + '.' + source);
        rate[field] = number;
      }
      rates[code] = rate;
    }
    return rates;
  }
  function convert(value, from, to, rates) {
    if (!Number.isFinite(value) || value <= 0) throw new Error('Valor inválido.');
    const bid = code => code === 'BRL' ? 1 : rates[code]?.bid;
    const a = bid(from), b = bid(to);
    if (![a, b].every(n => Number.isFinite(n) && n > 0)) throw new Error('Moeda indisponível.');
    return value * a / b;
  }
  const api = { totals, validateTransaction, loadRates, convert, API_URL };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.Finance = api;
})(globalThis);
