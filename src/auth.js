/* Authentication UI layered onto the existing application shell. */
(function () {
  'use strict';
  const form = document.getElementById('auth-form');
  const errorBox = document.getElementById('auth-error');
  let register = false;
  document.getElementById('auth-switch').addEventListener('click', () => {
    register = !register;
    document.getElementById('auth-name-row').hidden = !register;
    document.getElementById('auth-name').required = register;
    document.getElementById('auth-title').textContent = register ? 'Criar conta' : 'Entrar no FinTrack';
    document.getElementById('auth-submit').textContent = register ? 'Cadastrar' : 'Entrar';
    document.getElementById('auth-switch').textContent = register ? 'Já tenho uma conta' : 'Criar uma conta';
    document.getElementById('auth-password').autocomplete = register ? 'new-password' : 'current-password';
    errorBox.textContent = '';
  });
  form.addEventListener('submit', async event => {
    event.preventDefault();
    const submit = document.getElementById('auth-submit');
    if (submit.disabled) return;
    submit.disabled = true;
    errorBox.textContent = '';
    const credentials = {email: document.getElementById('auth-email').value.trim(), password: document.getElementById('auth-password').value};
    try {
      if (register) await FinTrackApi.request('/auth/register', {method: 'POST', body: JSON.stringify({...credentials, name: document.getElementById('auth-name').value.trim()})});
      const result = await FinTrackApi.request('/auth/login', {method: 'POST', body: JSON.stringify(credentials)});
      FinTrackApi.authenticate(result);
      await startSession(result.user);
      document.getElementById('auth-password').value = '';
      document.getElementById('auth-screen').hidden = true;
      document.getElementById('shell').hidden = false;
      requestAnimationFrame(renderAll);
    } catch (error) {
      FinTrackApi.clear();
      errorBox.textContent = error.message;
    } finally {
      submit.disabled = false;
    }
  });
  window.addEventListener('fintrack:logout', () => {
    endSession();
    document.getElementById('shell').hidden = true;
    document.getElementById('auth-screen').hidden = false;
    document.getElementById('auth-password').value = '';
    document.getElementById('auth-email').focus();
  });
  window.logout = async function () {
    try { await FinTrackApi.request('/auth/logout', {method: 'POST'}); }
    catch (error) { toast(error.message, 'erro'); return; }
    FinTrackApi.clear();
  };
})();
