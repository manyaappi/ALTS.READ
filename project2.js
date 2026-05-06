import React, { useState } from "react";

function App() {
  const [choice, setChoice] = useState("");
  const [inputTemp, setInputTemp] = useState("");
  const [result, setResult] = useState("");
  const [running, setRunning] = useState(true);

  const convertTemperature = () => {
    if (!inputTemp) {
      setResult("Please enter temperature");
      return;
    }

    if (choice === "1") {
      // Celsius to Fahrenheit
      const f = (parseFloat(inputTemp) * 9 / 5) + 32;
      setResult(`Fahrenheit: ${f.toFixed(2)}`);
    } else if (choice === "2") {
      // Fahrenheit to Celsius
      const c = (parseFloat(inputTemp) - 32) * 5 / 9;
      setResult(`Celsius: ${c.toFixed(2)}`);
    } else {
      setResult("Please select a valid option");
    }
  };

  // ✅ Running condition
  if (!running) {
    return (
      <div>
        <h2>Program Terminated</h2>
        <button onClick={() => setRunning(true)}>Restart</button>
      </div>
    );
  }

  // ✅ Main UI
  return (
    <div>
      <h2>Temperature Converter</h2>

      {/* Input */}
      <input
        type="text"
        placeholder="Enter temperature"
        value={inputTemp}
        onChange={(e) => setInputTemp(e.target.value)}
      />

      <br /><br />

      {/* Select */}
      <select onChange={(e) => setChoice(e.target.value)}>
        <option value="">Select Conversion</option>
        <option value="1">Celsius to Fahrenheit</option>
        <option value="2">Fahrenheit to Celsius</option>
      </select>

      <br /><br />

      {/* Convert Button */}
      <button onClick={convertTemperature}>
        Convert
      </button>

      {/* Stop Button */}
      <button onClick={() => setRunning(false)} style={{ marginLeft: "10px" }}>
        Stop Program
      </button>

      <br /><br />

      {/* Result */}
      <h3>{result}</h3>
    </div>
  );
}

export default App;