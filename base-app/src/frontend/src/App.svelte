<script>
  import { onMount } from 'svelte';
  import Header from './components/Header.svelte';
  import Footer from './components/Footer.svelte';
  import Home from './pages/Home.svelte';
  import Login from './pages/Login.svelte';
  import Signup from './pages/Signup.svelte';
  import ProductDetail from './pages/ProductDetail.svelte';
  import Cart from './pages/Cart.svelte';
  import Dashboard from './pages/Dashboard.svelte';
  
  let page = 'home';
  let currentUser = null;
  
  onMount(async () => {
    const path = window.location.pathname.slice(1) || 'home';
    page = path;
    try {
      const res = await fetch('/api/auth/profile/');
      if (res.ok) currentUser = await res.json();
    } catch (e) {}
    
    window.addEventListener('popstate', () => {
      page = window.location.pathname.slice(1) || 'home';
    });
  });
  
  function navigate(newPage) {
    page = newPage;
    window.history.pushState({}, '', `/${newPage === 'home' ? '' : newPage}`);
  }
  
  function handleLogin(user) {
    currentUser = user;
    navigate('dashboard');
  }
  
  function handleLogout() {
    currentUser = null;
    fetch('/api/auth/logout/', { method: 'POST' });
    navigate('home');
  }
</script>

<div class="d-flex flex-column min-vh-100">
  <Header {currentUser} on:logout={handleLogout} {navigate} />
  
  <main class="flex-grow-1 container py-4">
    {#if page === 'home'}
      <Home {navigate} />
    {:else if page === 'login'}
      <Login {navigate} on:login={handleLogin} />
    {:else if page === 'signup'}
      <Signup {navigate} on:login={handleLogin} />
    {:else if page === 'product'}
      <ProductDetail {navigate} />
    {:else if page === 'cart'}
      <Cart {navigate} />
    {:else if page === 'dashboard'}
      <Dashboard {navigate} {currentUser} />
    {/if}
  </main>
  
  <Footer />
</div>