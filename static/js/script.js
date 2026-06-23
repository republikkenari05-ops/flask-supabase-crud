// Konfirmasi sebelum hapus
function confirmDelete(nama) {
    return confirm(`Yakin ingin menghapus data "${nama}"?`);
}

// Auto-hide alert setelah 4 detik
setTimeout(() => {
    const alerts = document.querySelectorAll('.custom-alert');
    alerts.forEach(alert => {
        const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
        bsAlert.close();
    });
}, 4000);