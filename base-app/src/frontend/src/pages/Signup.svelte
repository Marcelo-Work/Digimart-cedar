<script>
  export let navigate;
  export let dispatch;
  
  let email = '';
  let password = '';
  let firstName = '';
  let lastName = '';
  let error = '';
  let loading = false;
  
  async function handleSignup(e) {
    e.preventDefault();
    loading = true;
    error = '';
    try {
      const res = await fetch('/api/auth/signup/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, password, username: email, first_name: firstName, last_name: lastName })
      });
      const data = await res.json();
      if (data.success) dispatch('login', data.user);
      else error = Object.values(data).flat().join(', ');
    } catch (e) { error = 'Network error'; }
    loading = false;
  }
</script>

<div class="row justify-content-center">
  <div class="col-md-6 col-lg-4">
    <div class="card">
      <div class="card-body p-4">
        <h2 class="text-center mb-4">Sign Up</h2>
        {#if error}<div class="alert alert-danger">{error}</div>{/if}
        <form on:submit={handleSignup}>
          <div class="mb-3"><label class="form-label">First Name</label><input type="text" class="form-control" bind:value={firstName} required /></div>
          <div class="mb-3"><label class="form-label">Last Name</label><input type="text" class="form-control" bind:value={lastName} required /></div>
          <div class="mb-3"><label class="form-label">Email</label><input type="email" class="form-control" bind:value={email} required /></div>
          <div class="mb-3"><label class="form-label">Password</label><input type="password" class="form-control" bind:value={password} required /></div>
          <button type="submit" class="btn btn-primary w-100" disabled={loading}>{#if loading}Creating...{:else}Sign Up{/if}</button>
        </form>
        <p class="text-center mt-3">Already have an account? <a href="/login" on:click|preventDefault={() => navigate('login')}>Login</a></p>
      </div>
    </div>
  </div>
</div>