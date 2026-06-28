/*
==========================================
Cloud Restaurant Registration JavaScript
==========================================
Features:
1. Show / Hide Password
2. Password Strength Meter
3. Live Password Match Checker
4. Loading Button Animation
==========================================
*/

document.addEventListener("DOMContentLoaded", function () {

    /* ==========================================
       SHOW / HIDE PASSWORD
    ========================================== */

    const toggleButtons = document.querySelectorAll(".toggle-password");

    toggleButtons.forEach(button => {

        button.addEventListener("click", function () {

            const targetId = this.dataset.target;
            const passwordInput = document.getElementById(targetId);

            if (passwordInput.type === "password") {

                passwordInput.type = "text";
                this.textContent = "🙈";

            } else {

                passwordInput.type = "password";
                this.textContent = "👁";

            }

        });

    });


    /* ==========================================
       PASSWORD STRENGTH
    ========================================== */

    const password = document.getElementById("id_password1");
    const strength = document.getElementById("password-strength");

    if (password && strength) {

        password.addEventListener("input", function () {

            const value = password.value;

            let score = 0;

            if (value.length >= 8) score++;
            if (/[A-Z]/.test(value)) score++;
            if (/[a-z]/.test(value)) score++;
            if (/[0-9]/.test(value)) score++;
            if (/[^A-Za-z0-9]/.test(value)) score++;

            if (value.length === 0) {

                strength.innerHTML = "";
                return;

            }

            if (score <= 2) {

                strength.innerHTML = "🔴 Weak Password";
                strength.style.color = "red";

            }

            else if (score <= 4) {

                strength.innerHTML = "🟡 Medium Password";
                strength.style.color = "orange";

            }

            else {

                strength.innerHTML = "🟢 Strong Password";
                strength.style.color = "green";

            }

        });

    }


    /* ==========================================
       PASSWORD MATCH CHECKER
    ========================================== */

    const password1 = document.getElementById("id_password1");
    const password2 = document.getElementById("id_password2");
    const passwordMatch = document.getElementById("password-match");

    if (password1 && password2 && passwordMatch) {

        function checkPasswords() {

            if (password2.value === "") {

                passwordMatch.innerHTML = "";
                return;

            }

            if (password1.value === password2.value) {

                passwordMatch.innerHTML = "✅ Passwords Match";
                passwordMatch.style.color = "limegreen";

            }

            else {

                passwordMatch.innerHTML = "❌ Passwords Do Not Match";
                passwordMatch.style.color = "red";

            }

        }

        password1.addEventListener("input", checkPasswords);
        password2.addEventListener("input", checkPasswords);

    }


    /* ==========================================
       SUBMIT BUTTON LOADING
    ========================================== */

    const form = document.querySelector("form");
    const submitButton = document.getElementById("register-btn");

    if (form && submitButton) {

        form.addEventListener("submit", function () {

            submitButton.disabled = true;

            submitButton.innerHTML = "Creating Account...";

        });

    }

});
