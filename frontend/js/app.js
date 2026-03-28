const API_URL = "http://localhost:8000";

async function fetchVendors() {
  let res = await fetch(`${API_URL}/vendors/`);
  return res.json();
}

async function fetchProducts() {
  let res = await fetch(`${API_URL}/products/`);
  return res.json();
}