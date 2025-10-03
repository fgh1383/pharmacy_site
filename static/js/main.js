document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener("click", function (e) {
        e.preventDefault();
        document.querySelector(this.getAttribute("href")).scrollIntoView({
            behavior: "smooth"
        });
    });
});


const revealElements = document.querySelectorAll(".reveal");

function revealOnScroll() {
    const windowHeight = window.innerHeight;
    revealElements.forEach(el => {
        const elementTop = el.getBoundingClientRect().top;
        if (elementTop < windowHeight - 100) {
            el.classList.add("active");
        }
    });
}

window.addEventListener("scroll", revealOnScroll);
revealOnScroll(); 

const navbar = document.querySelector(".navbar");
window.addEventListener("scroll", () => {
    if (window.scrollY > 50) {
        navbar.classList.add("navbar-shrink");
    } else {
        navbar.classList.remove("navbar-shrink");
    }
});
// main.js — اسکریپت‌های کوچک فرانت
document.addEventListener('DOMContentLoaded', function () {
  // فیلتر لیست داروخانه با جستجو (client-side simple)
  const searchInput = document.getElementById('pharmacy-search');
  if (searchInput) {
    searchInput.addEventListener('input', function (e) {
      const q = e.target.value.trim().toLowerCase();
      const items = document.querySelectorAll('.pharmacy-item');
      items.forEach(it => {
        const name = (it.dataset.name || '').toLowerCase();
        it.style.display = name.includes(q) ? '' : 'none';
      });
    });
  }

  // فیلتر شیفت‌ها بر اساس انتخاب داروخانه (submit ساده با JS)
  const filterPh = document.getElementById('filter-pharmacy');
  if (filterPh) {
    filterPh.addEventListener('change', function () {
      const val = this.value;
      const url = new URL(window.location.href);
      if (val) url.searchParams.set('pharmacy', val);
      else url.searchParams.delete('pharmacy');
      window.location.href = url.toString();
    });
  }
});
// نمایش پیغام خوش‌آمد در صفحه لندینگ
document.addEventListener("DOMContentLoaded", () => {
    const welcome = document.getElementById("welcome-message");
    if (welcome) {
        setTimeout(() => {
            welcome.classList.add("show");
        }, 500);
    }
});

