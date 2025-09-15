document.addEventListener('DOMContentLoaded', () => {
    const micBtn = document.getElementById('mic-btn');
    const resultElement = document.getElementById('result');
    
    micBtn.addEventListener('click', () => {
        // Handle the microphone button click
        fetch('/process_speech/', {
            method: 'POST',
            headers: {
                'X-CSRFToken': getCookie('csrftoken'),
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ command: 'start' }) // Adjust as needed
        })
        .then(response => response.json())
        .then(data => {
            resultElement.textContent = data.predicted_mail || 'No result';
        })
        .catch(error => console.error('Error:', error));
    });
});

// Utility function to get CSRF token
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}
