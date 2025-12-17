import { useState } from "react";
import api from "../api/api";
import { useNavigate } from "react-router-dom";
import "./CreateRide.css"

function CreateRide() {
  const [pickup, setPickup] = useState("");
  const [drop, setDrop] = useState("");
  const [rideDate, setRideDate] = useState("");
  const [rideTime, setRideTime] = useState("");

  const navigate = useNavigate();
  const userId = localStorage.getItem("user_id");

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      await api.post("/ride/request", {
        user_id: Number(userId),
        pickup,
        drop,
        ride_date: rideDate,
        ride_time: rideTime,
      });

      alert("Ride created successfully");
      navigate("/dashboard");
    } catch (err) {
      alert("Failed to create ride");
    }
  };

  return (
    <div className="create-ride-container">
  <div className="create-ride">
    <h2>Create Ride</h2>

    <form onSubmit={handleSubmit}>
      <input 
        placeholder="Pickup Location" 
        onChange={e => setPickup(e.target.value)} 
      />
      <input 
        placeholder="Drop Location" 
        onChange={e => setDrop(e.target.value)} 
      />
      <input 
        type="date" 
        onChange={e => setRideDate(e.target.value)} 
      />
      <input 
        type="time" 
        onChange={e => setRideTime(e.target.value)} 
      />

      <button type="submit">Create Ride</button>
    </form>
  </div>
</div>
  );
}

export default CreateRide;
