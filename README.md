# Ahmedabad Land Registry - OpenStreetMap Edition

A full-stack blockchain-based land registry application for Ahmedabad, Gujarat, using OpenStreetMap and Leaflet for map visualization.

## 🗺️ Map System

This application uses **OpenStreetMap** with **Leaflet** instead of Google Maps:
- **Tile Provider**: OpenStreetMap (https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png)
- **Map Library**: Leaflet 1.9.4
- **React Integration**: react-leaflet 4.2.1
- **Area Calculation**: @turf/turf 6.5.0

## ✨ Features

- **Interactive Map**: View land parcels across Ahmedabad with OpenStreetMap tiles
- **Polygon Visualization**: Display land parcels as colored polygons
- **Status-based Coloring**: Different colors for claimed, available, and sold lands
- **Listed Properties**: Orange highlight for listed properties
- **Area Calculation**: Precise area calculation using Turf.js
- **Hover Tooltips**: Show land details on hover
- **Coordinate Display**: Real-time cursor coordinates
- **Map Bounds**: Restricted to Ahmedabad city limits
- **Zoom Controls**: Custom zoom in/out and reset view buttons
- **Dashboard**: View all land parcels in a table format
- **Responsive Design**: Works on desktop and mobile devices

## 🚀 Getting Started

### Prerequisites

- Node.js (v16 or higher)
- npm or yarn

### Installation

1. **Install Frontend Dependencies**:
   ```bash
   cd frontend
   npm install
   ```

2. **Install Backend Dependencies** (if backend exists):
   ```bash
   cd ../backend
   npm install
   ```

### Running the Application

1. **Start Frontend**:
   ```bash
   cd frontend
   npm run dev
   ```

   The application will be available at `http://localhost:3000`

2. **Start Backend** (if applicable):
   ```bash
   cd backend
   npm start
   ```

## 📁 Project Structure

```
dmp2/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── MapView.jsx      # Main map component with Leaflet
│   │   │   └── Dashboard.jsx     # Dashboard component
│   │   ├── data/
│   │   │   └── mockLandData.js   # Land parcel data
│   │   ├── App.jsx               # Main app component
│   │   ├── main.jsx              # Entry point
│   │   └── index.css             # Global styles
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
├── backend/                      # Backend code (if exists)
└── README.md
```

## 🔧 Configuration

### Backend environment (backend/.env)

For admin approval (IPFS upload) to work, set in `backend/.env`:

```env
# Required for IPFS (fallback used if missing)
IPFS_API_URL=https://ipfs.infura.io:5001/api/v0

# Required for Infura IPFS authentication (get from Infura dashboard)
IPFS_PROJECT_ID=your_project_id
IPFS_PROJECT_SECRET=your_project_secret
```

If `IPFS_API_URL` is unset, the backend uses the Infura URL above. If using Infura, set both `IPFS_PROJECT_ID` and `IPFS_PROJECT_SECRET` or uploads will be rejected. Check the backend console for `[ipfs] IPFS Upload Error:` and `ENV CHECK:` on startup.

### Map Settings

- **Center**: Ahmedabad, Gujarat (23.0225°N, 72.5714°E)
- **Default Zoom**: 13
- **Min Zoom**: 11 (prevents excessive zoom out)
- **Max Zoom**: 18
- **Bounds**: Restricted to Ahmedabad city limits

### Dependencies

#### Frontend
- `react`: ^18.2.0
- `react-dom`: ^18.2.0
- `leaflet`: ^1.9.4
- `react-leaflet`: ^4.2.1
- `@turf/turf`: ^6.5.0
- `lucide-react`: ^0.294.0
- `tailwindcss`: ^3.3.6

## 🗑️ Removed Google Maps

All Google Maps dependencies have been removed:
- ❌ `@react-google-maps/api`
- ❌ `google-maps` API key
- ❌ `REACT_APP_GOOGLE_MAPS_API_KEY` environment variable
- ❌ Google Maps script loading
- ❌ `GoogleMap` component
- ❌ `LoadScript` component

## 📝 Notes

- The map is restricted to Ahmedabad bounds to prevent panning outside the city
- Area calculations use Turf.js for accurate measurements in square meters
- Polygon colors indicate land status (blue=claimed, green=available, red=sold, orange=listed)
- All coordinates are stored in [longitude, latitude] format internally and converted to [latitude, longitude] for Leaflet

## 🎨 UI/UX

The interface is designed to resemble the Indian land record portal "BhuNaksha":
- Clean GIS-style interface
- Thin boundary parcel lines
- Light fill colors
- Professional government-style layout
- Tooltip showing land details on hover

## 📄 License

© 2026 Blockchain Land Ledger | GLS University | Gray Acumen
