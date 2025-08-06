'use client'

import { useState } from "react"; 

export default function Home() {

  const [userList, setUserList] = useState([]);
  const getdata =async() => {

    const url = "https://www.apirequest.in/user/api/";
  try {
    const response = await fetch(url);
    if (!response.ok) {
      throw new Error(`Response status: ${response.status}`);
    }

    const json = await response.json();
    setUserList(json);
  } catch (error) {
    console.error(error.message);
  
  }
  }
  return (

        <div>
          {
            userList.map((obj,index)=>{
              return(
                <div key={index}>
                  <img src={obj.img}/>
                  <h1>{obj.name}</h1>
                  <h2>{obj.email}</h2>
                  <h3>{obj.city}</h3>

                </div>
              )
            })
          }
          <button onClick={getdata}>Click to get the user data</button>


    </div>
  );
}




