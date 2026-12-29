
// Student Login Validation

function studentLogin() {

    // Get input values
    let username = document.getElementById("username").value;
    let password = document.getElementById("password").value;

    // Check login credentials
    if (username === "" || password === "") {
        alert("Please enter username and password");
    }
    else if (username === "student" && password === "12345") {
        alert("Login Successful! Welcome Student.");
        window.location.href = "dashboard.html";
    }
    else {
        alert("Invalid Username or Password");
    }
}
