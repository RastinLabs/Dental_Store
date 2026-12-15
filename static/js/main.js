(function () {
  // منوی موبایل
  var toggle = document.querySelector(".menu-toggle");
  var links = document.getElementById("nav-links");
  if (toggle && links) {
    toggle.addEventListener("click", function () {
      var open = links.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // گالری تصاویر محصول
  var main = document.getElementById("pd-main");
  document.querySelectorAll(".pd-thumbs button").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var img = main.querySelector("img");
      if (!img) { img = document.createElement("img"); main.innerHTML = ""; main.appendChild(img); }
      img.src = btn.dataset.src;
    });
  });

  // انتخاب تعداد
  var qty = document.querySelector(".qty");
  if (qty) {
    var input = qty.querySelector("input");
    qty.querySelectorAll("button").forEach(function (b) {
      b.addEventListener("click", function () {
        var v = (parseInt(input.value, 10) || 1) + parseInt(b.dataset.step, 10);
        var max = parseInt(input.max, 10) || 999;
        input.value = Math.min(Math.max(v, 1), max);
      });
    });
  }
})();
