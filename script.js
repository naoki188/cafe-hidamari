// 喫茶ひだまり — 簡易インタラクション

document.addEventListener('DOMContentLoaded', () => {
  // フッター年号
  const yearEl = document.getElementById('year');
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  // モバイルナビ開閉
  const toggle = document.querySelector('.nav-toggle');
  const navList = document.querySelector('.nav-list');
  if (toggle && navList) {
    const setNavLabel = (isOpen) => {
      toggle.setAttribute('aria-expanded', String(isOpen));
      toggle.setAttribute('aria-label', isOpen ? 'メニューを閉じる' : 'メニューを開く');
    };
    toggle.addEventListener('click', () => {
      const isOpen = navList.classList.toggle('open');
      setNavLabel(isOpen);
    });
    navList.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => {
        navList.classList.remove('open');
        setNavLabel(false);
      });
    });
  }

  // メニュータブ切り替え
  const tabButtons = document.querySelectorAll('.tab-btn');
  const panels = document.querySelectorAll('.menu-panel');
  tabButtons.forEach((btn) => {
    btn.addEventListener('click', () => {
      const target = btn.dataset.tab;
      tabButtons.forEach((b) => b.classList.toggle('active', b === btn));
      panels.forEach((p) => p.classList.toggle('active', p.dataset.panel === target));
    });
  });

  // お問い合わせフォーム（デモ：実送信はしません）
  const form = document.getElementById('contact-form');
  const status = document.getElementById('form-status');
  if (form && status) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      if (!form.checkValidity()) {
        status.textContent = '未入力の項目があります。ご確認ください。';
        status.style.color = '#b5673a';
        return;
      }
      const name = form.name.value.trim();
      status.textContent = `${name} 様、ありがとうございます。送信内容を確認しました（デモ動作のため実際には送信されていません）。`;
      status.style.color = '#8f4e29';
      form.reset();
    });
  }
});
