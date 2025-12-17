import { useState } from "react";
import api from "../api/api";
import "./RideMatches.css"

function RideMatch() {
  const [rideId, setRideId] = useState("");
  const [matches, setMatches] = useState([]);
  const [error, setError] = useState("");

  const findMatches = async () => {
    setError("");
    setMatches([]);

    if (!rideId) {
      setError("Please enter ride ID");
      return;
    }

    try {
      const res = await api.get(`/ride/match/${rideId}`);
      console.log("MATCH RESPONSE:", res.data); // 🔑 DEBUG LINE

      setMatches(res.data.matches);
    } catch (err) {
      console.error(err);
      setError("Failed to fetch matches");
    }
  };

  return (
    <div className="ride-match-container">
  <div className="ride-match-box">
    <h2>Find Ride Matches</h2>

    <div className="search-section">
      <input
        type="number"
        placeholder="Enter Ride ID"
        value={rideId}
        onChange={(e) => setRideId(e.target.value)}
      />
      <button onClick={findMatches}>Find Matches</button>
    </div>

    {error && <p className="error-message">{error}</p>}

    <h3>Matches</h3>

    {matches.length === 0 && <p className="no-matches">No matches found</p>}

    {matches.map((m) => (
      <div key={m.ride_id} className="match-item">
        <p>Ride ID: {m.ride_id}</p>
        <p>User ID: {m.user_id}</p>
        <div className="match-route">
          <span>{m.pickup}</span>
          <span>→</span>
          <span>{m.drop}</span>
        </div>
        <div className="match-datetime">
          <span>{m.ride_date}</span>
          <span>{m.ride_time}</span>
        </div>
      </div>
    ))}
  </div>
</div>
  );
}

export default RideMatch;
