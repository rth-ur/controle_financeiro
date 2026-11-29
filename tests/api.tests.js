const { test } = require('node:test');
const assert = require('node:assert/strict');
const F = require('../src/finance.js');
const fixture = () => Object.fromEntries(['USD','EUR','BTC'].map((code, i) => [code+'BRL', {bid:String([5,6,300000][i]),ask:'7',high:'8',low:'4',pctChange:'-0.2'}]));
const response = data => async () => ({ok:true,json:async()=>data});
test('CT01 saldo vazio e saldo negativo', () => {
 assert.deepEqual(F.totals([]),{rec:0,dep:0,sal:0});
 assert.deepEqual(F.totals([{tipo:'receita',val:100},{tipo:'despesa',val:150}]),{rec:100,dep:150,sal:-50});
});
test('CT02 soma monetaria em centavos e valores do banco', () => {
 assert.deepEqual(F.totals([{tipo:'receita',val:'0.1'},{tipo:'receita',val:0.2},{tipo:'despesa',val:0.3}]),{rec:0.3,dep:0.3,sal:0});
});
test('CT03 transacao valida', () => assert.deepEqual(F.validateTransaction({desc:'Sal?rio',val:100,tipo:'receita'}),{desc:'',val:'',tipo:''}));
test('CT04 descricao e tipo obrigatorios', () => {
 const e=F.validateTransaction({desc:'  ',val:1,tipo:'outro'});assert.ok(e.desc);assert.ok(e.tipo);
});
test('CT05 valores invalidos', () => {
 for(const val of [0,-1,NaN,Infinity,-Infinity]) assert.ok(F.validateTransaction({desc:'Teste',tipo:'despesa',val}).val);
});
test('CT06 integracao do adaptador com transporte simulado', async () => {
 const rates=await F.loadRates(async(url, options)=>{assert.equal(url,F.API_URL);assert.ok(options.signal instanceof AbortSignal);return {ok:true,json:async()=>fixture()};});
 assert.equal(rates.USD.bid,5);assert.equal(rates.EUR.pct,-0.2);assert.equal(rates.BTC.code,'BTC');
});
test('CT07 falha HTTP', async () => assert.rejects(F.loadRates(async()=>({ok:false,status:503})),/HTTP 503/));
test('CT08 rede e timeout propagados', async () => {
 for(const message of ['offline','timeout']) await assert.rejects(F.loadRates(async()=>{throw new Error(message)}),new RegExp(message));
});
test('CT09 JSON invalido', async () => assert.rejects(F.loadRates(async()=>({ok:true,json:async()=>{throw new SyntaxError('JSON invalido')}})),SyntaxError));
test('CT10 campos ausentes e cotacoes invalidas', async () => {
 await assert.rejects(F.loadRates(response({})),/Cota\u00e7\u00e3o inv\u00e1lida/);
 for(const value of ['',null,'abc','5abc','Infinity','0','-1']) {const data=fixture();data.USDBRL.bid=value;await assert.rejects(F.loadRates(response(data)),/Cota\u00e7\u00e3o inv\u00e1lida/);}
});
test('CT11 conversao direta, inversa, cruzada e mesma moeda', () => {
 const rates={USD:{bid:5},EUR:{bid:6}};
 assert.equal(F.convert(10,'USD','BRL',rates),50);
 assert.equal(F.convert(50,'BRL','USD',rates),10);
 assert.equal(F.convert(12,'USD','EUR',rates),10);
 assert.equal(F.convert(10,'USD','USD',rates),10);
});
test('CT12 conversao rejeita valor ou moeda invalidos', () => {
 for(const value of [0,-1,NaN,Infinity]) assert.throws(()=>F.convert(value,'BRL','USD',{USD:{bid:5}}),/Valor inv\u00e1lido/);
 assert.throws(()=>F.convert(1,'BRL','XYZ',{}),/Moeda indispon\u00edvel/);
});
