
function increaseQty() {
  let qty = document.getElementById("quantity");
  qty.value = parseInt(qty.value) + 1;
}

function decreaseQty() {
  let qty = document.getElementById("quantity");
  if (parseInt(qty.value) > 1) {
    qty.value = parseInt(qty.value) - 1;
  }
}

/* product detail page second image */
function changeImage(imageUrl) {
  const mainImage = document.getElementById("mainProductImage");
  mainImage.src = imageUrl;
}