<script>
  import { onMount } from 'svelte';
  export let navigate;
  
  let products = [];
  let loading = true;
  let searchQuery = '';
  
  onMount(async () => {
    await loadProducts();
  });
  
  async function loadProducts(query = '') {
    loading = true;
    try {
      const url = query ? `/api/products/?q=${encodeURIComponent(query)}` : '/api/products/';
      const res = await fetch(url);
      products = await res.json();
    } catch (e) {}
    loading = false;
  }
  
  function handleSearch(e) {
    e.preventDefault();
    if (searchQuery.trim()) loadProducts(searchQuery.trim());
    else loadProducts();
  }
  
  function viewProduct(id) {
    navigate(`product/${id}`);
  }
</script>

<div class="row mb-4">
  <div class="col-md-8">
    <h1 class="display-6">Featured Products</h1>
    <p class="text-muted">Discover amazing digital goods</p>
  </div>
  <div class="col-md-4">
    <form on:submit={handleSearch} class="d-flex">
      <input type="text" class="form-control me-2" bind:value={searchQuery} placeholder="Search products..." data-testid="search-input" />
      <button class="btn btn-primary" type="submit">Search</button>
    </form>
  </div>
</div>

{#if loading}
  <div class="text-center py-5"><div class="spinner-border text-primary"></div></div>
{:else}
  <div class="row g-4">
    {#each products as product}
      <div class="col-md-4 col-lg-3">
        <div class="card h-100" data-testid="product-card">
          <div class="card-body">
            <h5 class="card-title" data-testid="product-title">{product.title}</h5>
            <p class="card-text text-muted">{product.description}</p>
            <h4 class="text-primary">${product.price}</h4>
            <button class="btn btn-primary w-100 mt-2" on:click={() => viewProduct(product.id)}>View Details</button>
          </div>
        </div>
      </div>
    {/each}
  </div>
{/if}