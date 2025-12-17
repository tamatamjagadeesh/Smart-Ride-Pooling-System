import { Link } from "react-router-dom";
import "./Home.css"

function Home() {
  return (
    <div className="home-container">
  <div className="home-content">
    <h2>Welcome To RidePool</h2>
    

    <div className="button-group">
      <Link to="/login">
        <button>Login</button>
      </Link>

      <Link to="/register">
        <button>Register</button>
      </Link>
    </div>
  </div>
</div>
  );
}

export default Home;
