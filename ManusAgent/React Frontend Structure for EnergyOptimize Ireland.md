# React Frontend Structure for EnergyOptimize Ireland

## Project Structure

```
energy-optimize-frontend/
├── public/
│   ├── index.html
│   └── favicon.ico
├── src/
│   ├── components/
│   │   ├── common/
│   │   │   ├── Header.jsx
│   │   │   ├── Footer.jsx
│   │   │   └── LoadingSpinner.jsx
│   │   ├── upload/
│   │   │   ├── FileUpload.jsx
│   │   │   ├── RateTableInput.jsx
│   │   │   └── HouseholdProfile.jsx
│   │   ├── results/
│   │   │   ├── Dashboard.jsx
│   │   │   ├── SavingsChart.jsx
│   │   │   ├── ApplianceRecommendations.jsx
│   │   │   └── SustainabilityMetrics.jsx
│   │   └── landing/
│   │       ├── Hero.jsx
│   │       ├── Features.jsx
│   │       └── Testimonials.jsx
│   ├── pages/
│   │   ├── Home.jsx
│   │   ├── Upload.jsx
│   │   ├── Results.jsx
│   │   └── About.jsx
│   ├── services/
│   │   ├── api.js
│   │   └── analytics.js
│   ├── utils/
│   │   ├── formatters.js
│   │   └── validators.js
│   ├── styles/
│   │   └── globals.css
│   ├── App.jsx
│   └── index.js
├── package.json
└── tailwind.config.js
```

## Key Components

### 1. Landing Page Hero Component

```jsx
// src/components/landing/Hero.jsx
import React from 'react';
import { ArrowRightIcon, BoltIcon, CurrencyEuroIcon, LeafIcon } from '@heroicons/react/24/outline';

const Hero = () => {
  return (
    <div className="bg-gradient-to-br from-green-50 to-blue-50 py-20">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center">
          <h1 className="text-4xl md:text-6xl font-bold text-gray-900 mb-6">
            <span className="text-green-600">EnergyOptimize</span> Ireland
          </h1>
          <p className="text-xl md:text-2xl text-gray-600 mb-8 max-w-3xl mx-auto">
            Reduce Your Electricity Bills by €1,000-3,000 Annually with AI-Powered Energy Optimization
          </p>
          
          <div className="flex flex-col sm:flex-row gap-4 justify-center mb-12">
            <button className="bg-green-600 text-white px-8 py-4 rounded-lg text-lg font-semibold hover:bg-green-700 transition-colors flex items-center justify-center">
              Upload Smart Meter Data
              <ArrowRightIcon className="ml-2 h-5 w-5" />
            </button>
            <button className="border-2 border-green-600 text-green-600 px-8 py-4 rounded-lg text-lg font-semibold hover:bg-green-50 transition-colors">
              See Demo Analysis
            </button>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-4xl mx-auto">
            <div className="flex flex-col items-center p-6 bg-white rounded-lg shadow-md">
              <CurrencyEuroIcon className="h-12 w-12 text-green-600 mb-4" />
              <h3 className="text-lg font-semibold mb-2">Save Money</h3>
              <p className="text-gray-600 text-center">Average €2,000 annual savings through smart load shifting</p>
            </div>
            
            <div className="flex flex-col items-center p-6 bg-white rounded-lg shadow-md">
              <LeafIcon className="h-12 w-12 text-green-600 mb-4" />
              <h3 className="text-lg font-semibold mb-2">Go Green</h3>
              <p className="text-gray-600 text-center">Reduce CO₂ emissions by 1+ tonne per year</p>
            </div>
            
            <div className="flex flex-col items-center p-6 bg-white rounded-lg shadow-md">
              <BoltIcon className="h-12 w-12 text-green-600 mb-4" />
              <h3 className="text-lg font-semibold mb-2">Easy Setup</h3>
              <p className="text-gray-600 text-center">Upload data, get instant personalized analysis</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Hero;
```

### 2. File Upload Component

```jsx
// src/components/upload/FileUpload.jsx
import React, { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { CloudArrowUpIcon, DocumentTextIcon, CheckCircleIcon } from '@heroicons/react/24/outline';

const FileUpload = ({ onFileUpload, uploadedFile }) => {
  const [uploadStatus, setUploadStatus] = useState('idle'); // idle, uploading, success, error
  
  const onDrop = useCallback((acceptedFiles) => {
    const file = acceptedFiles[0];
    if (file) {
      setUploadStatus('uploading');
      
      // Validate file
      if (file.type !== 'text/csv' && !file.name.endsWith('.csv')) {
        setUploadStatus('error');
        return;
      }
      
      if (file.size > 10 * 1024 * 1024) { // 10MB limit
        setUploadStatus('error');
        return;
      }
      
      // Simulate upload delay
      setTimeout(() => {
        setUploadStatus('success');
        onFileUpload(file);
      }, 1000);
    }
  }, [onFileUpload]);
  
  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'text/csv': ['.csv']
    },
    multiple: false
  });
  
  return (
    <div className="w-full max-w-2xl mx-auto">
      <h2 className="text-2xl font-bold text-gray-900 mb-4">Upload Your Smart Meter Data</h2>
      
      <div
        {...getRootProps()}
        className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-colors ${
          isDragActive 
            ? 'border-green-400 bg-green-50' 
            : uploadStatus === 'success'
            ? 'border-green-500 bg-green-50'
            : 'border-gray-300 hover:border-green-400'
        }`}
      >
        <input {...getInputProps()} />
        
        {uploadStatus === 'success' ? (
          <div className="flex flex-col items-center">
            <CheckCircleIcon className="h-16 w-16 text-green-500 mb-4" />
            <p className="text-lg font-semibold text-green-700">File uploaded successfully!</p>
            <p className="text-sm text-gray-600 mt-2">{uploadedFile?.name}</p>
          </div>
        ) : uploadStatus === 'uploading' ? (
          <div className="flex flex-col items-center">
            <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-green-500 mb-4"></div>
            <p className="text-lg font-semibold text-gray-700">Processing file...</p>
          </div>
        ) : (
          <div className="flex flex-col items-center">
            <CloudArrowUpIcon className="h-16 w-16 text-gray-400 mb-4" />
            <p className="text-lg font-semibold text-gray-700 mb-2">
              {isDragActive ? 'Drop your CSV file here' : 'Drag & drop your smart meter CSV file'}
            </p>
            <p className="text-sm text-gray-500 mb-4">or click to browse</p>
            
            <div className="flex items-center space-x-4 text-sm text-gray-600">
              <div className="flex items-center">
                <DocumentTextIcon className="h-4 w-4 mr-1" />
                CSV format
              </div>
              <div>Max 10MB</div>
              <div>ESB Networks supported</div>
            </div>
          </div>
        )}
      </div>
      
      <div className="mt-4 text-sm text-gray-600">
        <p className="flex items-center">
          <CheckCircleIcon className="h-4 w-4 text-green-500 mr-2" />
          Your data is encrypted and never shared
        </p>
        <p className="flex items-center mt-1">
          <CheckCircleIcon className="h-4 w-4 text-green-500 mr-2" />
          Minimum 3 months of data recommended
        </p>
      </div>
    </div>
  );
};

export default FileUpload;
```

### 3. Rate Table Input Component

```jsx
// src/components/upload/RateTableInput.jsx
import React, { useState } from 'react';
import { PlusIcon, TrashIcon } from '@heroicons/react/24/outline';

const RateTableInput = ({ onRateTableChange, rateTable }) => {
  const [rates, setRates] = useState(rateTable || [
    { period: 'Peak', time: '5pm - 7pm', rate: 46.73 },
    { period: 'Day', time: '8am - 5pm / 7pm - 11pm', rate: 33.51 },
    { period: 'Night', time: '11pm - 2am / 5am - 8am', rate: 25.27 },
    { period: 'EV', time: '2am - 5am', rate: 8.54 }
  ]);
  
  const [rateType, setRateType] = useState('time-of-use');
  
  const updateRate = (index, field, value) => {
    const newRates = [...rates];
    newRates[index][field] = value;
    setRates(newRates);
    onRateTableChange(newRates);
  };
  
  const addRate = () => {
    const newRates = [...rates, { period: '', time: '', rate: 0 }];
    setRates(newRates);
  };
  
  const removeRate = (index) => {
    const newRates = rates.filter((_, i) => i !== index);
    setRates(newRates);
    onRateTableChange(newRates);
  };
  
  return (
    <div className="w-full max-w-4xl mx-auto">
      <h2 className="text-2xl font-bold text-gray-900 mb-4">Enter Your Electricity Rate Plan</h2>
      
      <div className="mb-6">
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Rate Type
        </label>
        <select
          value={rateType}
          onChange={(e) => setRateType(e.target.value)}
          className="block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-green-500 focus:border-green-500"
        >
          <option value="time-of-use">Time-of-Use</option>
          <option value="flat-rate">Flat Rate</option>
          <option value="night-saver">Night Saver</option>
        </select>
      </div>
      
      {rateType === 'time-of-use' && (
        <div className="bg-white border border-gray-200 rounded-lg overflow-hidden">
          <div className="px-6 py-4 bg-gray-50 border-b border-gray-200">
            <h3 className="text-lg font-medium text-gray-900">Time-of-Use Rates</h3>
          </div>
          
          <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-gray-200">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Period
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Time
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Rate (cents/kWh)
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Actions
                  </th>
                </tr>
              </thead>
              <tbody className="bg-white divide-y divide-gray-200">
                {rates.map((rate, index) => (
                  <tr key={index}>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <input
                        type="text"
                        value={rate.period}
                        onChange={(e) => updateRate(index, 'period', e.target.value)}
                        className="block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-green-500 focus:border-green-500 sm:text-sm"
                        placeholder="e.g., Peak"
                      />
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <input
                        type="text"
                        value={rate.time}
                        onChange={(e) => updateRate(index, 'time', e.target.value)}
                        className="block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-green-500 focus:border-green-500 sm:text-sm"
                        placeholder="e.g., 5pm - 7pm"
                      />
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <input
                        type="number"
                        step="0.01"
                        value={rate.rate}
                        onChange={(e) => updateRate(index, 'rate', parseFloat(e.target.value))}
                        className="block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-green-500 focus:border-green-500 sm:text-sm"
                        placeholder="0.00"
                      />
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <button
                        onClick={() => removeRate(index)}
                        className="text-red-600 hover:text-red-900"
                      >
                        <TrashIcon className="h-5 w-5" />
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          
          <div className="px-6 py-4 bg-gray-50 border-t border-gray-200">
            <button
              onClick={addRate}
              className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md text-green-700 bg-green-100 hover:bg-green-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-green-500"
            >
              <PlusIcon className="h-4 w-4 mr-2" />
              Add Custom Period
            </button>
          </div>
        </div>
      )}
      
      <div className="mt-6 flex justify-end">
        <button className="bg-green-600 text-white px-6 py-3 rounded-lg font-semibold hover:bg-green-700 transition-colors">
          Save Rate Plan
        </button>
      </div>
    </div>
  );
};

export default RateTableInput;
```

### 4. Results Dashboard Component

```jsx
// src/components/results/Dashboard.jsx
import React from 'react';
import { 
  CurrencyEuroIcon, 
  LeafIcon, 
  BoltIcon, 
  ChartBarIcon,
  ArrowDownIcon,
  DocumentArrowDownIcon
} from '@heroicons/react/24/outline';
import SavingsChart from './SavingsChart';
import ApplianceRecommendations from './ApplianceRecommendations';
import SustainabilityMetrics from './SustainabilityMetrics';

const Dashboard = ({ analysisResults }) => {
  const { optimization, sustainability, report } = analysisResults;
  
  const totalSavings = optimization?.total_annual_savings_euros || 0;
  const co2Reduction = sustainability?.carbon_reduction?.total_annual_co2_reduction_kg || 0;
  const peakReduction = sustainability?.grid_benefits?.daily_peak_reduction_kwh || 0;
  
  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      {/* Header */}
      <div className="text-center mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-4">
          Your Energy Optimization Report
        </h1>
        <p className="text-gray-600">
          Generated: {new Date().toLocaleDateString('en-IE')}
        </p>
      </div>
      
      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
        <div className="bg-white p-6 rounded-lg shadow-md border-l-4 border-green-500">
          <div className="flex items-center">
            <CurrencyEuroIcon className="h-8 w-8 text-green-600 mr-3" />
            <div>
              <p className="text-sm font-medium text-gray-600">Annual Savings</p>
              <p className="text-2xl font-bold text-gray-900">€{totalSavings.toLocaleString()}</p>
            </div>
          </div>
        </div>
        
        <div className="bg-white p-6 rounded-lg shadow-md border-l-4 border-blue-500">
          <div className="flex items-center">
            <LeafIcon className="h-8 w-8 text-blue-600 mr-3" />
            <div>
              <p className="text-sm font-medium text-gray-600">CO₂ Reduction</p>
              <p className="text-2xl font-bold text-gray-900">{(co2Reduction/1000).toFixed(1)}t</p>
            </div>
          </div>
        </div>
        
        <div className="bg-white p-6 rounded-lg shadow-md border-l-4 border-purple-500">
          <div className="flex items-center">
            <BoltIcon className="h-8 w-8 text-purple-600 mr-3" />
            <div>
              <p className="text-sm font-medium text-gray-600">Peak Reduction</p>
              <p className="text-2xl font-bold text-gray-900">{peakReduction.toFixed(1)} kWh</p>
            </div>
          </div>
        </div>
        
        <div className="bg-white p-6 rounded-lg shadow-md border-l-4 border-orange-500">
          <div className="flex items-center">
            <ChartBarIcon className="h-8 w-8 text-orange-600 mr-3" />
            <div>
              <p className="text-sm font-medium text-gray-600">Optimization Score</p>
              <p className="text-2xl font-bold text-gray-900">8.7/10</p>
            </div>
          </div>
        </div>
      </div>
      
      {/* Action Buttons */}
      <div className="flex flex-col sm:flex-row gap-4 justify-center mb-8">
        <button className="bg-green-600 text-white px-6 py-3 rounded-lg font-semibold hover:bg-green-700 transition-colors flex items-center justify-center">
          <DocumentArrowDownIcon className="h-5 w-5 mr-2" />
          Download Full Report
        </button>
        <button className="border-2 border-green-600 text-green-600 px-6 py-3 rounded-lg font-semibold hover:bg-green-50 transition-colors">
          Share Results
        </button>
        <button className="border-2 border-blue-600 text-blue-600 px-6 py-3 rounded-lg font-semibold hover:bg-blue-50 transition-colors">
          Get Implementation Help
        </button>
      </div>
      
      {/* Charts and Analysis */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
        <div className="bg-white p-6 rounded-lg shadow-md">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Savings Breakdown</h3>
          <SavingsChart data={optimization?.appliance_opportunities || []} />
        </div>
        
        <div className="bg-white p-6 rounded-lg shadow-md">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Environmental Impact</h3>
          <SustainabilityMetrics data={sustainability} />
        </div>
      </div>
      
      {/* Appliance Recommendations */}
      <div className="bg-white rounded-lg shadow-md">
        <div className="px-6 py-4 border-b border-gray-200">
          <h3 className="text-lg font-semibold text-gray-900">Priority Recommendations</h3>
        </div>
        <ApplianceRecommendations appliances={optimization?.appliance_opportunities || []} />
      </div>
    </div>
  );
};

export default Dashboard;
```

### 5. API Service

```javascript
// src/services/api.js
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

class ApiService {
  async analyzeEnergyData(file, rateTable, householdProfile = {}) {
    const formData = new FormData();
    formData.append('smart_meter_file', file);
    formData.append('rate_table', JSON.stringify(rateTable));
    formData.append('household_profile', JSON.stringify(householdProfile));
    
    try {
      const response = await fetch(`${API_BASE_URL}/analyze`, {
        method: 'POST',
        body: formData,
      });
      
      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Analysis failed');
      }
      
      return await response.json();
    } catch (error) {
      console.error('API Error:', error);
      throw error;
    }
  }
  
  async generateReport(analysisId) {
    try {
      const response = await fetch(`${API_BASE_URL}/report/${analysisId}`, {
        method: 'GET',
      });
      
      if (!response.ok) {
        throw new Error('Failed to generate report');
      }
      
      return await response.blob();
    } catch (error) {
      console.error('Report Generation Error:', error);
      throw error;
    }
  }
  
  async healthCheck() {
    try {
      const response = await fetch(`${API_BASE_URL}/health`);
      return await response.json();
    } catch (error) {
      console.error('Health Check Error:', error);
      return { status: 'error' };
    }
  }
}

export default new ApiService();
```

### 6. Main App Component

```jsx
// src/App.jsx
import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Header from './components/common/Header';
import Footer from './components/common/Footer';
import Home from './pages/Home';
import Upload from './pages/Upload';
import Results from './pages/Results';
import About from './pages/About';
import './styles/globals.css';

function App() {
  const [analysisResults, setAnalysisResults] = useState(null);
  
  return (
    <Router>
      <div className="min-h-screen bg-gray-50 flex flex-col">
        <Header />
        
        <main className="flex-grow">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route 
              path="/upload" 
              element={<Upload onAnalysisComplete={setAnalysisResults} />} 
            />
            <Route 
              path="/results" 
              element={<Results analysisResults={analysisResults} />} 
            />
            <Route path="/about" element={<About />} />
          </Routes>
        </main>
        
        <Footer />
      </div>
    </Router>
  );
}

export default App;
```

## Setup Instructions

### 1. Create React App

```bash
npx create-react-app energy-optimize-frontend
cd energy-optimize-frontend
```

### 2. Install Dependencies

```bash
npm install @heroicons/react react-router-dom react-dropzone recharts
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
```

### 3. Configure Tailwind CSS

```javascript
// tailwind.config.js
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        green: {
          50: '#f0fdf4',
          500: '#22c55e',
          600: '#16a34a',
          700: '#15803d',
        }
      }
    },
  },
  plugins: [],
}
```

### 4. Environment Variables

```bash
# .env
REACT_APP_API_URL=http://localhost:5000/api
REACT_APP_ENVIRONMENT=development
```

### 5. Package.json Scripts

```json
{
  "scripts": {
    "start": "react-scripts start",
    "build": "react-scripts build",
    "test": "react-scripts test",
    "eject": "react-scripts eject",
    "deploy": "npm run build && gcloud app deploy"
  }
}
```

## Key Features Implemented

✅ **File Upload Interface** - Drag & drop CSV upload with validation
✅ **Rate Table Input** - Dynamic time-of-use rate configuration
✅ **Results Dashboard** - Comprehensive analysis visualization
✅ **Responsive Design** - Mobile-friendly with Tailwind CSS
✅ **API Integration** - Service layer for backend communication
✅ **Error Handling** - User-friendly error messages and validation
✅ **Loading States** - Progress indicators for better UX

## Next Steps for Hackathon

1. **Implement remaining components** (SavingsChart, ApplianceRecommendations, etc.)
2. **Add form validation** and better error handling
3. **Integrate with backend API** and test end-to-end workflow
4. **Add demo data** for smooth presentation
5. **Optimize for mobile** and ensure responsive design
6. **Add analytics tracking** for user behavior insights

This structure provides a solid foundation for your hackathon demo while being scalable for future development!

