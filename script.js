document.getElementById('loginBtn').addEventListener('click', async() => {
    const email= document.getElementById('email').value;
    const password = document.getElementById('password').value;

    const res = await fetch ('http://localhost:5000/login', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({email: email, password: password})
    });

    const data= await res.json();

    document.getElementById('output').textContent= JSON.stringify(data, null, 2);

    if (data.token) {
        localStorage.setItem('token', data.token);
        console.log('token salvato', data.token);
    }
})