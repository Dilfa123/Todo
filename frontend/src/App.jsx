import { useEffect, useState } from 'react'
import axios from 'axios'
import './App.css'

function App() {

  const [task, setTask] = useState([])
  const [title, setTitle] = useState("")

  const fetchTasks = async () => {
    const response = await axios.get(
      'http://127.0.0.1:8000/api/'
    )

    setTask(response.data)
  }

  useEffect(() => {
    fetchTasks()
  }, [])

  const addTask = async () => {

    if(title.trim()===""){
      return
    }

    await axios.post(
      'http://127.0.0.1:8000/api/',
      {
        title:title,
        completed:false
      }
    )

    setTitle("")
    fetchTasks()
  }

  return (
    <div className="container">

      <div className="heading">
        <h1>Todo List ✨</h1>
        <p>Manage your daily tasks easily</p>
      </div>

      <div className="input-box">

        <input
          type='text'
          placeholder='Enter a task'
          value={title}
          onChange={(e)=>setTitle(e.target.value)}
        />

        <button onClick={addTask}>
          Add
        </button>

      </div>

      {
        task.map((task)=>(
          <div className="task" key={task.id}>

            <h3>{task.title}</h3>

            <button className="delete-btn">
              Delete
            </button>

          </div>
        ))
      }

    </div>
  )
}

export default App