# Station Master Dashboard - Nearby Hospitals Feature 🏥

## New Feature Added

Real-time nearby hospitals finder for Station Master Dashboard using OpenStreetMap Overpass API (free, no API key required).

## Features

### 1. Real-Time Hospital Search
- Automatically loads hospitals within 25km radius when dashboard loads
- Uses OpenStreetMap Overpass API (free, open-source)
- Searches for both hospitals and clinics
- No API key required

### 2. Hospital Information Displayed
For each hospital, shows:
- **Name** - Hospital/Clinic name
- **Type** - Hospital or Clinic
- **Distance** - Calculated distance from station in km
- **Address** - Full address if available
- **Phone** - Contact number
- **Emergency** - Emergency services availability
- **ETA** - Estimated time to reach (distance × 2 minutes)

### 3. Interactive Features
- **Refresh Button** - Manually reload hospitals list
- **Get Directions** - Opens Google Maps with directions from station to hospital
- **Call Button** - Direct phone call to hospital (if phone available)
- **Hover Effects** - Beautiful animations on hospital cards

### 4. Smart Sorting
- Hospitals sorted by distance (nearest first)
- Shows top 10 closest hospitals
- Distance calculated using Haversine formula

### 5. Beautiful UI
- Gradient hospital cards
- Color-coded distance badges
- Grid layout for hospital details
- Smooth animations and transitions
- Loading and error states

## Technical Implementation

### API Used
**OpenStreetMap Overpass API**
- Free and open-source
- No API key required
- Real-time data
- Worldwide coverage

### Query Details
```javascript
Searches for:
- amenity=hospital (within 25km)
- amenity=clinic (within 25km)
Returns: name, location, phone, emergency status
```

### Distance Calculation
Uses Haversine formula to calculate accurate distance between:
- Station coordinates (latitude, longitude)
- Hospital coordinates

### Integration
- Loads automatically on page load
- Refresh button for manual updates
- Coordinates passed from Flask backend
- JavaScript handles API calls and rendering

## Example Output

For Chennai Central (MAS):
```
🏥 Nearby Hospitals (Within 25km)

1. Government General Hospital
   Clinic
   📍 Park Town, Chennai
   Phone: +91-44-25281351
   Emergency: yes
   ETA: ~3 min
   Distance: 1.5 km
   [Get Directions] [Call]

2. Apollo Hospital
   Hospital
   📍 Greams Road, Chennai
   Phone: +91-44-28296000
   Emergency: yes
   ETA: ~8 min
   Distance: 4.2 km
   [Get Directions] [Call]
```

## Benefits

✅ Real-time hospital data
✅ No API costs (free OpenStreetMap)
✅ Accurate distance calculations
✅ Direct navigation integration
✅ Emergency contact information
✅ Beautiful, modern UI
✅ Mobile responsive
✅ Fast loading

## Browser Compatibility

✓ Chrome/Edge (latest)
✓ Firefox (latest)
✓ Safari (latest)
✓ Mobile browsers

Station masters can now quickly find and contact nearby hospitals during emergencies!
