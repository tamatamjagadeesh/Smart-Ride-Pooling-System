import api from "../api/api";

function RideAcceptance({ match }) {
  const respond = async (accepted) => {
    try {
      await api.post("/ride/accept", {
        match_id: match.match_id,
        ride_id: match.ride_id,
        accepted: accepted,
      });

      alert(accepted ? "Ride accepted!" : "Ride rejected!");
    } catch (err) {
      alert(err.response?.data?.detail || "Action failed");
    }
  };

  return (
    <div style={{ border: "2px solid green", padding: 10, marginTop: 20 }}>
      <h3>Match Request</h3>
      <p><b>Match ID:</b> {match.match_id}</p>

      <button onClick={() => respond(true)}>Accept</button>
      <button onClick={() => respond(false)}>Reject</button>
    </div>
  );
}

export default RideAcceptance;
