<script>
  export let currentUser = null;
  export let navigate;
  export let dispatch;
  
  function handleLogout() {
    dispatch('logout');
  }
</script>

<nav class="navbar navbar-expand-lg navbar-dark mb-4">
  <div class="container">
    <a class="navbar-brand" href="/" on:click|preventDefault={() => navigate('home')}>🛒 DigiMart</a>
    
    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
      <span class="navbar-toggler-icon"></span>
    </button>
    
    <div class="collapse navbar-collapse" id="navbarNav">
      <ul class="navbar-nav me-auto">
        <li class="nav-item">
          <a class="nav-link" href="/" on:click|preventDefault={() => navigate('home')}>Home</a>
        </li>
        {#if currentUser}
          <li class="nav-item">
            <a class="nav-link" href="/dashboard" on:click|preventDefault={() => navigate('dashboard')}>Dashboard</a>
          </li>
          <li class="nav-item">
            <a class="nav-link" href="/cart" on:click|preventDefault={() => navigate('cart')}>Cart</a>
          </li>
        {/if}
      </ul>
      
      <ul class="navbar-nav">
        {#if currentUser}
          <li class="nav-item"><span class="nav-link">Welcome, {currentUser.username}</span></li>
          <li class="nav-item"><button class="btn btn-outline-light" on:click={handleLogout}>Logout</button></li>
        {:else}
          <li class="nav-item"><a class="btn btn-outline-light me-2" href="/login" on:click|preventDefault={() => navigate('login')}>Login</a></li>
          <li class="nav-item"><a class="btn btn-light" href="/signup" on:click|preventDefault={() => navigate('signup')}>Sign Up</a></li>
        {/if}
      </ul>
    </div>
  </div>
</nav>