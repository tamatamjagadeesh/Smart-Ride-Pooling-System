import { useState } from "react";
import { Link } from "react-router-dom";
import FindMatches from "./FindMatches";
import RideAcceptance from "./RideAcceptance";
import "./Dashboard.css";

function Dashboard() {

  const email = localStorage.getItem("email");
  const [matches, setMatches] = useState([]);

  return (
     <div className="dashboard">
      <h1>Dashboard</h1>
      <p>Logged in as: {email}</p>

      <Link to="/create-ride">Create Ride</Link>
      <hr />

      {/* FindMatches MUST update matches */}
      <FindMatches setMatches={setMatches} />

      

      {matches.map((m) => (
        <RideAcceptance key={m.match_id + m.ride_id} match={m} />
      ))}
    </div>
  );
}

export default Dashboard;
