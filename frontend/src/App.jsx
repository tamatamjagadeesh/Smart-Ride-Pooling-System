import { Routes, Route, Navigate } from "react-router-dom";
import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./pages/Dashboard";
import CreateRide from "./pages/CreateRide";
import RideMatches from "./pages/RideMatches";
import ProtectedRoute from "./components/ProtectedRoute";
import ConfirmedRide from "./pages/ConfirmedRide";
import Home from "./pages/Home";

function App() {
  return (
  <div className="app-container">
    <Routes>
      {/* Public routes */}
      <Route path="/" element={<Home />} />
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />

      {/* Protected route */}
      <Route
        path="/dashboard"
        element={
          <ProtectedRoute>
            <Dashboard />
          </ProtectedRoute>
        }
      />
      <Route
          path="/create-ride"
          element={
            <ProtectedRoute>
              <CreateRide />
            </ProtectedRoute>
          }
        />

        <Route
          path="/matches"
          element={
            <ProtectedRoute>
              <RideMatches />
            </ProtectedRoute>
          }
        />
      <Route path="/confirmed/:matchId" element={<ConfirmedRide />} />
      {/* Fallback */}
      <Route path="*" element={<Navigate to="/" />} />
    </Routes>
  </div>
    
  );
}

export default App;
