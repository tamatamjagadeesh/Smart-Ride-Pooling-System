import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import api from "../api/api";

function ConfirmedRide() {
  const { matchId } = useParams();
  const [ride, setRide] = useState(null);

  useEffect(() => {
    const fetchRide = async () => {
      try {
        const res = await api.get(`/ride/confirmed/${matchId}`);
        setRide(res.data);
      } catch (err) {
        alert("No confirmed ride found");
      }
    };

    fetchRide();
  }, [matchId]);

  if (!ride) return <p>Loading...</p>;

  return (
    <div>
      <h2>✅ Ride Confirmed</h2>

      <h3>Passenger A</h3>
      <p>Name: {ride.ride_a.name}</p>
      <p>Email: {ride.ride_a.email}</p>
      <p>{ride.ride_a.pickup} → {ride.ride_a.drop}</p>
      <p>{ride.ride_a.date} at {ride.ride_a.time}</p>

      <hr />

      <h3>Passenger B</h3>
      <p>Name: {ride.ride_b.name}</p>
      <p>Email: {ride.ride_b.email}</p>
      <p>{ride.ride_b.pickup} → {ride.ride_b.drop}</p>
      <p>{ride.ride_b.date} at {ride.ride_b.time}</p>
    </div>
  );
}

export default ConfirmedRide;
