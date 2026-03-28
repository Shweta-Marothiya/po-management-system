// ✅ Add Row with AI Button
function addRow() {
  let row = `
    <tr>
      <td>
        <input class="product" placeholder="Product Name"/>
        <button onclick="autoDesc(this)">Auto</button>
        <p class="desc" style="font-size:12px; color:gray;"></p>
      </td>
      <td><input class="price" placeholder="Price"/></td>
      <td><input class="qty" placeholder="Qty"/></td>
      <td><button onclick="removeRow(this)">X</button></td>
    </tr>
  `;
  $("#poTable").append(row);
}

// ✅ Remove Row
function removeRow(btn) {
  $(btn).closest("tr").remove();
}

// ✅ AI Description Function
function generateDescription(productName) {
  return `This ${productName} is high quality and reliable. Perfect for business usage.`;
}

// ✅ Auto Description Button Logic
function autoDesc(btn) {
  let row = $(btn).closest("tr");
  let productName = row.find(".product").val();

  if (!productName) {
    alert("Please enter product name first");
    return;
  }

  let desc = generateDescription(productName);
  row.find(".desc").text(desc);
}

// ✅ Calculate Total with 5% Tax
function calculateTotal() {
  let total = 0;

  $("#poTable tr").each(function () {
    let price = parseFloat($(this).find(".price").val()) || 0;
    let qty = parseInt($(this).find(".qty").val()) || 0;

    total += price * qty;
  });

  total += total * 0.05; // 5% tax
  return total.toFixed(2);
}

// ✅ Submit PO
function submitPO() {
  let items = [];

  $("#poTable tr").each(function () {
    let price = $(this).find(".price").val();
    let qty = $(this).find(".qty").val();

    if (price && qty) {
      items.push({
        price: parseFloat(price),
        qty: parseInt(qty)
      });
    }
  });

  let total = calculateTotal();

  fetch("http://localhost:8000/create-po", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      ref_no: "PO-123",
      vendor_id: 1,
      items: items
    })
  })
  .then(res => res.json())
  .then(data => {
    alert("PO Created Successfully! Total: ₹" + total);
  })
  .catch(err => {
    console.error(err);
    alert("Error creating PO");
  });
}