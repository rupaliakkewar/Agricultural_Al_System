
import { useState } from "react";

function FarmerRegistration() {

    const [formData, setFormData] = useState({
        farmer_name: "",
        village: "",
        crop: "",
        quantity: "",
        mobile: "",
        password: ""
    });

    const [message, setMessage] = useState("");
    const [loading, setLoading] = useState(false);

    const handleChange = (e) => {

        const { name, value } = e.target;

        setFormData({
            ...formData,
            [name]: value
        });
    };

    const handleSubmit = async (e) => {

        e.preventDefault();

        setMessage("");
        setLoading(true);

        try {

            const response = await fetch(
                "http://127.0.0.1:5000/api/farmers",
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    body: JSON.stringify({
                        ...formData,
                        quantity: Number(formData.quantity)
                    })
                }
            );

            const data = await response.json();

            if (!response.ok || !data.success) {
                throw new Error(
                    data.message || data.error || "Registration failed"
                );
            }

            setMessage(data.message);

            setFormData({
                farmer_name: "",
                village: "",
                crop: "",
                quantity: "",
                mobile: "",
                password: ""
            });

        } catch (error) {

            setMessage(error.message);

        } finally {

            setLoading(false);
        }
    };

    return (

        <div className="farmer-container">

            <div className="farmer-card">

                <h2>Farmer Registration</h2>

                <p>Register yourself for agricultural procurement.</p>

                <form onSubmit={handleSubmit}>

                    <label>Farmer Name</label>

                    <input
                        type="text"
                        name="farmer_name"
                        placeholder="Enter farmer name"
                        value={formData.farmer_name}
                        onChange={handleChange}
                        required
                    />

                    <label>Village</label>

                    <input
                        type="text"
                        name="village"
                        placeholder="Enter village name"
                        value={formData.village}
                        onChange={handleChange}
                        required
                    />

                    <label>Crop</label>

                    <select
                        name="crop"
                        value={formData.crop}
                        onChange={handleChange}
                        required
                    >

                        <option value="">Select Crop</option>
                        <option value="Wheat">Wheat</option>
                        <option value="Rice">Rice</option>
                        <option value="Cotton">Cotton</option>
                        <option value="Soybean">Soybean</option>
                        <option value="Tur">Tur</option>
                        <option value="Gram">Gram</option>
                        <option value="Maize">Maize</option>

                    </select>

                    <label>Crop Quantity (Quintals)</label>

                    <input
                        type="number"
                        name="quantity"
                        placeholder="Enter crop quantity"
                        min="0.01"
                        step="0.01"
                        value={formData.quantity}
                        onChange={handleChange}
                        required
                    />

                    <label>Create Password</label>

                    <input
                        type="password"
                        name="password"
                        placeholder="Create Password"
                        value={formData.password}
                        onChange={handleChange}
                        minLength="8"
                        required
                    />

                    <label>Mobile Number</label>

                    <input
                        type="tel"
                        name="mobile"
                        placeholder="Enter 10-digit mobile number"
                        pattern="[6-9][0-9]{9}"
                        maxLength="10"
                        value={formData.mobile}
                        onChange={handleChange}
                        required
                    />

                    <button type="submit" disabled={loading}>

                        {loading ? "Registering..." : "Register Farmer"}

                    </button>

                </form>

                {message && (

                    <div className="registration-message">
                        {message}
                    </div>

                )}

            </div>

        </div>
    );
}

export default FarmerRegistration;