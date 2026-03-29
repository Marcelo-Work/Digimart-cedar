<script>
  // NO dispatcher needed. We just call the function passed from App.svelte
  export let currentUser;
  export let navigate;
  export let onLogout; // <--- Receive the function directly

  function handleLogoutClick() {
    console.log("🔴 Header: Calling parent logout function...");
    
    // 1. Call the parent function IMMEDIATELY
    if (onLogout) {
      onLogout(); 
    }
    
    // 2. Navigate (redundant but safe)
    navigate('home');
  }
</script>

<nav class="navbar navbar-expand-lg navbar-dark mb-4" style="background-color: #4f46e5;">
  <div class="container">
    <a class="navbar-brand fw-bold" href="/" on:click|preventDefault={() => navigate('home')}>
      🛒 DigiMart
    </a>
    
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
          <li class="nav-item d-flex align-items-center me-3">
            <span class="navbar-text text-white">
              Welcome, <strong>{currentUser.username || currentUser.email}</strong>
            </span>
          </li>
          <li class="nav-item">
            <!-- Directly call our local handler -->
            <button class="btn btn-outline-light btn-sm" on:click={handleLogoutClick}>
              Logout
            </button>
          </li>
        {:else}
          <li class="nav-item">
            <a class="btn btn-outline-light btn-sm me-2" href="/login" on:click|preventDefault={() => navigate('login')}>Login</a>
          </li>
          <li class="nav-item">
            <a class="btn btn-light btn-sm" href="/signup" on:click|preventDefault={() => navigate('signup')}>Sign Up</a>
          </li>
        {/if}
      </ul>
    </div>
  </div>
</nav>