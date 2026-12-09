let Yourname = document.getElementById('your-name');
let Youremail = document.getElementById('your-email');
let Emailpassword = document.getElementById('email-password');
let Friendname = document.getElementById('friend-name');
let Friendemail = document.getElementById('friend-email');
let Authform = document.getElementById('authform');

Authform.addEventListener('submit', async function(e) {
    e.preventDefault();

    const myNameVal = Yourname.value.trim();
    const myEmailVal = Youremail.value.trim().toLowerCase();
    const myPassVal = Emailpassword.value.trim();
    const friendNameVal = Friendname.value.trim();
    const friendEmailVal = Friendemail.value.trim().toLowerCase();

    if (!myNameVal || !myEmailVal || !myPassVal || !friendNameVal || !friendEmailVal) {
        alert("Please saare fields fill karein!");
        return;
    }

    localStorage.setItem("Yourname", myNameVal);
    localStorage.setItem("Youremail", myEmailVal);
    localStorage.setItem("Emailpassword", myPassVal);
    localStorage.setItem("Friendname", friendNameVal);
    localStorage.setItem("Friendemail", friendEmailVal);

    try {
        const response = await fetch('/api/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                myName: myNameVal,
                myEmail: myEmailVal,
                myPassword: myPassVal,
                friendName: friendNameVal,
                friendEmail: friendEmailVal
            })
        });

        if (response.ok) {
            alert("Form submit ho gaya aur data save ho gaya!");
            Authform.reset();
            window.location.href = "/chatbox";
        } else {
            alert("Server error! Data save nahi ho saka.");
        }
    } catch (error) {
        alert("Server connect nahi ho raha! Apna server check karein.");
    }
});
