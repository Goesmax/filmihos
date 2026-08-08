// Em Breve nos Cinemas — abre/fecha o modal do cartaz ao clicar no
// título ou no cartaz do filme.

(function () {
  "use strict";

  let lastFocusedElement = null;

  function openModal(modal) {
    if (!modal) return;
    lastFocusedElement = document.activeElement;
    modal.hidden = false;
    document.body.style.overflow = "hidden";

    const closeBtn = modal.querySelector(".modal__close");
    if (closeBtn) closeBtn.focus();
  }

  function closeModal(modal) {
    if (!modal) return;
    modal.hidden = true;
    document.body.style.overflow = "";
    if (lastFocusedElement) lastFocusedElement.focus();
  }

  function getOpenModal() {
    return document.querySelector(".modal:not([hidden])");
  }

  document.addEventListener("click", function (event) {
    const opener = event.target.closest("[data-open-modal]");
    if (opener) {
      const modal = document.getElementById(opener.dataset.openModal);
      openModal(modal);
      return;
    }

    const closer = event.target.closest("[data-close-modal]");
    if (closer) {
      closeModal(closer.closest(".modal"));
    }
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") {
      closeModal(getOpenModal());
    }
  });
})();
