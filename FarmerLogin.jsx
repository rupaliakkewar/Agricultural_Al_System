import React, { useState } from "react";

function FarmerLogin() {

    const [mobile, setMobile] = useState("");
    const [password, setPassword] = useState("");
    const [message, setMessage] = useState("");

    const handleLogin = async (e) => {
        e.preventDefault();

        try {
            const response = await fetch(
                "http://127.0.0.1:5000/api/farmer-login",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        mobile,
                        password
                    })
                }
            );

            const result = await response.json();

            if (response.ok && result.success) {

                setMessage("Login successful!");

                localStorage.setItem(
    "farmer",
    JSON.stringify(data.farmer)
);

window.location.reload();

            } else {
                setMessage(result.message);
            }

        } catch (error) {
            setMessage("Unable to connect to backend.");
        }
    };

    return (
        <div className="login-container">

            <h2>Farmer Login</h2>

            <form onSubmit={handleLogin}>

                <input
                    type="tel"
                    placeholder="Enter Mobile Number"
                    value={mobile}
                    onChange={(e) => setMobile(e.target.value)}
                    required
                />

                <input
                    type="password"
                    placeholder="Enter Password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    required
                />

                <button type="submit">
                    Login
                </button>

            </form>

            <p>{message}</p>

        </div>
    );
}

export default FarmerLogin;