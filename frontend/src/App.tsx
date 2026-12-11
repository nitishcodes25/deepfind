import {useState, useEffect} from 'react'

const API_URL =  import.meta.env.VITE_API_URL as string;

const App = () => {
  const [status, setStatus] = useState('Checking');

  useEffect(()=>{
    fetch(`${API_URL}/health`)
    .then((r)=> r.json())
    .then((d: {status: string}) => setStatus(d.status))
    .catch(()=> setStatus("backend reachable"))
  },[]);

  return <h1>Backend status: {status}</h1>
}

export default App