/* Authentication UI layered onto the existing application shell. */
(function () {
  'use strict';
  const form = document.getElementById('auth-form');
  const errorBox = document.getElementById('auth-error');
  let register = false;
  const toggle = document.getElementById('auth-switch');
  function mode(signup) {
    register = signup;
    document.getElementById('auth-password').minLength = register ? 15 : 1;
    document.getElementById('auth-name-row').hidden = !register;
    document.getElementById('auth-name').required = register;
    document.getElementById('auth-title').textContent = register ? 'Criar conta' : 'Entrar no FinTrack';
    document.getElementById('auth-submit').textContent = register ? 'Cadastrar' : 'Entrar';
    document.getElementById('auth-switch').textContent = register ? 'Já tenho uma conta' : 'Criar uma conta';
    document.getElementById('auth-password').autocomplete = register ? 'new-password' : 'current-password';
    errorBox.textContent = '';
  }
  toggle.addEventListener('click', () => mode(!register));
  form.addEventListener('submit', async event => {
    event.preventDefault();
    const submit = document.getElementById('auth-submit');
    if (submit.disabled) return;
    if (register && !document.getElementById('auth-name').value.trim()) {
      errorBox.textContent = 'Informe seu nome.';
      return;
    }
    submit.disabled = toggle.disabled = true;
    submit.textContent = register ? 'Criando conta…' : 'Entrando…';
    let created = false;
    errorBox.textContent = '';
    const credentials = {email: document.getElementById('auth-email').value.trim(), password: document.getElementById('auth-password').value};
    try {
      if (register) {
        await FinTrackApi.request('/auth/register', {method: 'POST', body: JSON.stringify({...credentials, name: document.getElementById('auth-name').value.trim()})});
        created = true;
      }
      const result = await FinTrackApi.request('/auth/login', {method: 'POST', body: JSON.stringify(credentials)});
      FinTrackApi.authenticate(result);
      submit.textContent = 'Carregando dados…';
      await startSession(result.user);
      document.getElementById('auth-password').value = '';
      document.getElementById('auth-screen').hidden = true;
      document.getElementById('shell').hidden = false;
      requestAnimationFrame(renderAll);
    } catch (error) {
      if (FinTrackApi.authenticated()) FinTrackApi.clear();
      if (created) mode(false);
      errorBox.textContent = (created ? 'Conta criada. Entre novamente. ' : '') + error.message;
    } finally {
      submit.disabled = toggle.disabled = false;
      submit.textContent = register ? 'Cadastrar' : 'Entrar';
    }
  });
  window.addEventListener('fintrack:logout', event => {
    document.getElementById('shell').hidden = true;
    document.getElementById('auth-screen').hidden = false;
    document.getElementById('auth-password').value = '';
    mode(false);
    errorBox.textContent = event.detail || '';
    document.getElementById('auth-email').value = '';
    document.getElementById('auth-name').value = '';
    document.getElementById('auth-email').focus();
    endSession();
  });
  window.logout = async function () {
    try { await FinTrackApi.request('/auth/logout', {method: 'POST'}); }
    catch {
      if (FinTrackApi.authenticated()) FinTrackApi.clear('Sessão local encerrada. Não foi possível confirmar a revogação no servidor.');
      return;
    }
    FinTrackApi.clear();
  };
})();
