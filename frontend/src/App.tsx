import { useEffect, useState } from 'react';


function App() {
    const leagues = [
      { id: 253, name: "MLS" },
      { id: 203, name: "Copa Libertadores" },
      { id: 848, name: "Liga MX" },
      { id: 152, name: "Brazil Serie A" },
      { id: 94, name: "J League" }
    ];
  
  type Match = { teams: string; time: string; venue: string };
  const [matches, setMatches] = useState<Match[]>([]);
  const [selectedLeague, setSelectedLeague] = useState<number>(leagues[0].id);


  useEffect(() => {
    fetch(`http://localhost:8000/api/matches/today?league=${selectedLeague}`)
      .then(res => res.json())
      .then(data => {
        setMatches(data.matches);
      })
      .catch(err => {
        console.error("Failed to fetch matches:", err);
      });
  }, [selectedLeague]);

  return (
    <div className="bg-black text-white min-h-screen p-8">
      <label className="block mb-4">
        <span className="text-white">Choose a league:</span>
        <select
          value={selectedLeague}
          onChange={(e) => setSelectedLeague(Number(e.target.value))}
          className="mt-1 block w-full p-2 bg-gray-800 text-white rounded"
        >
          {leagues.map((league) => (
            <option key={league.id} value={league.id}>
              {league.name}
            </option>
          ))}
        </select>
      </label>
      <h1 className="text-3xl font-bold mb-4">Today's Matches</h1>
      <ul className="space-y-2">
        {matches.map((match, index) => (
          <li key={index} className="p-2 bg-gray-800 rounded">{match.teams}</li>
        ))}
      </ul>
    </div>
  );
}

// function App() {
//   return (
//     <div className="p-4 text-center">
//       <h1 className="text-3xl font-bold">Footy Dashboard</h1>
//       <p className="text-gray-600">Coming soon: live stats, transfers, and more!</p>
//     </div>
//   )
// }

export default App