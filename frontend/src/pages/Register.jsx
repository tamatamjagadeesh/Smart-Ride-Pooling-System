import { useState } from "react";
import { Link } from "react-router-dom";
import api from "../api/api";
import "./Register.css"

function Register() {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const handleRegister = async () => {
    try {
      await api.post("/register", {
        name,
        email,
        password,
      });
      alert("Registered successfully");
    } catch (err) {
      alert("Registration failed");
    }
  };

  return (
    <div className="register-container">
      <div className="register-box">
        <h2>Register</h2>
        <p className="register-subtitle">Create your account to get started</p>

        <div className="input-group">
          <input 
            placeholder="Full Name" 
            onChange={e => setName(e.target.value)} 
          />
        </div>

        <div className="input-group">
          <input 
            placeholder="Email" 
            onChange={e => setEmail(e.target.value)} 
          />
        </div>

        <div className="input-group">
          <input
            type="password"
            placeholder="Password"
            onChange={e => setPassword(e.target.value)}
          />
        </div>

        <button onClick={handleRegister}>Register</button>

        <p className="login-link">
          Already have an account? <Link to="/login">Login here</Link>
        </p>
      </div>
    </div>
  );
}

export default Register;