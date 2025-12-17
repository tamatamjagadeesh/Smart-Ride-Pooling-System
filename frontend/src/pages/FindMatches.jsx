import { useState } from "react";
import api from "../api/api";
import RideAcceptance from "./RideAcceptance";
import "./FindMatches.css"

function FindMatches() {
  const [rideId, setRideId] = useState("");
  const [matches, setMatches] = useState([]);
  const [createdMatch, setCreatedMatch] = useState(null);

  const findMatches = async () => {
    try {
      const res = await api.get(`/ride/match/${rideId}`);
      setMatches(res.data.matches);
      setCreatedMatch(null);
    } catch {
      alert("Failed to fetch matches");
    }
  };

  const createMatch = async (otherRideId) => {
    try {
      const res = await api.post("/ride/match/request", {
        ride_a_id: Number(rideId),
        ride_b_id: Number(otherRideId),
      });

      setCreatedMatch({
        match_id: res.data.match_id,
        ride_id: Number(rideId),
      });
    } catch (err) {
      alert(err.response?.data?.detail || "Match creation failed");
    }
  };

  return (
    <div className="find-matches">
      <h2>Find Ride Matches</h2>

      <input
        value={rideId}
        onChange={(e) => setRideId(e.target.value)}
        placeholder="Enter your Ride ID"
      />

      <button onClick={findMatches}>Find Matches</button>

      <h3>Matching Rides</h3>

      {matches.map((m) => (
        <div key={m.ride_id} style={{ border: "1px solid black", margin: 10 }}>
          <p><b>Ride ID:</b> {m.ride_id}</p>
          <p>{m.pickup} → {m.drop}</p>
          <button onClick={() => createMatch(m.ride_id)}>
            Send Match Request
          </button>
        </div>
      ))}

      {createdMatch && (
        <RideAcceptance match={createdMatch} />
      )}
    </div>
  );
}

export default FindMatches;
