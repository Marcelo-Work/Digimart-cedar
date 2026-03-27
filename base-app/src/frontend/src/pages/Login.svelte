<script>
  export let navigate;
  export let dispatch;
  
  let email = '';
  let password = '';
  let error = '';
  let loading = false;
  
  async function handleLogin(e) {
    e.preventDefault();
    loading = true;
    error = '';
    try {
      const res = await fetch('/api/auth/login/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, password })
      });
      const data = await res.json();
      if (data.success) dispatch('login', data.user);
      else error = data.error || 'Login failed';
    } catch (e) { error = 'Network error'; }
    loading = false;
  }
</script>

<div class="row justify-content-center">
  <div class="col-md-6 col-lg-4">
    <div class="card">
      <div class="card-body p-4">
        <h2 class="text-center mb-4">Login</h2>
        {#if error}<div class="alert alert-danger">{error}</div>{/if}
        <form on:submit={handleLogin}>
          <div class="mb-3">
            <label class="form-label">Email</label>
            <input type="email" class="form-control" bind:value={email} required data-testid="login-email" />
          </div>
          <div class="mb-3">
            <label class="form-label">Password</label>
            <input type="password" class="form-control" bind:value={password} required data-testid="login-password" />
          </div>
          <button type="submit" class="btn btn-primary w-100" disabled={loading} data-testid="login-submit">
            {#if loading}<span class="spinner-border spinner-border-sm"></span>{:else}Login{/if}
          </button>
        </form>
        <p class="text-center mt-3">Don't have an account? <a href="/signup" on:click|preventDefault={() => navigate('signup')}>Sign Up</a></p>
      </div>
    </div>
  </div>
</div>