function startCoding() {
    const userId = document.getElementById('userId').value.trim();
    if (!userId) {
        alert('Please enter a user ID');
        return;
    }
    window.location.href = `/ide/${userId}`;
}

document.getElementById('userId')?.addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        startCoding();
    }
});
