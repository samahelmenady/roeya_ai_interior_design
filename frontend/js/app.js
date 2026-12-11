/* ===================================================
   ROEYA | رؤيــة — script.js
   =================================================== */


/* ============================================================
   INIT
   ============================================================ */
document.addEventListener("DOMContentLoaded", () => {
  injectLightingContent();
  resInitCompactForm();
  comInitCompactForm();
  admInitCompactForm();
  hosInitCompactForm();
  applyLanguage(); // Ensure initial state is correct

  const resRoomImg = document.getElementById("res-room-img");
  if (resRoomImg) {
    resRoomImg.addEventListener("click", openResultZoom);
    resRoomImg.addEventListener("keydown", (e) => {
      if (e.key === "Enter") openResultZoom();
    });
  }
  const resZoomDlg = document.getElementById("res-zoom");
  if (resZoomDlg) {
    resZoomDlg.addEventListener("click", (e) => {
      if (e.target === resZoomDlg) resZoomDlg.close();
    });
  }

  // Show home section
  showSection("home");
});
