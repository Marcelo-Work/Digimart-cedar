<script>
  import { onMount } from 'svelte';
  export let navigate;
  export let currentUser;
  
  let orders = [];
  let loading = true;
  
  onMount(async () => {
    try {
      const ordersRes = await fetch('/api/orders/');
      if (ordersRes.ok) orders = await ordersRes.json();
    } catch (e) {}
    loading = false;
  });
</script>

<h2>Dashboard</h2>
{#if loading}
  <div class="spinner-border"></div>
{:else if currentUser}
  <div class="card mb-4">
    <div class="card-body">
      <h4>Welcome, {currentUser.first_name} {currentUser.last_name}</h4>
      <p>Email: {currentUser.email}</p>
      <p>Role: {currentUser.role}</p>
    </div>
  </div>
  <h3>Order History</h3>
  {#if orders.length === 0}<p>No orders yet</p>
  {:else}
    <div class="list-group">{#each orders as order}<div class="list-group-item"><strong>Order #{order.id}</strong> - ${order.total_amount} - {order.status}</div>{/each}</div>
  {/if}
{/if}