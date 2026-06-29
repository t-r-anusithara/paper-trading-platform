"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import api from "@/lib/api";

export default function Home() {

  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const router = useRouter();

  const handleLogin = async () => {

    try {

      const response = await api.post(
        "/token/",
        {
          username,
          password,
        }
      );

      localStorage.setItem(
        "access_token",
        response.data.access
      );

      localStorage.setItem(
        "refresh_token",
        response.data.refresh
      );

      router.push("/dashboard");

    }

    catch (error) {

      console.log(error);
    }
  };

  return (

    <div className="min-h-screen flex items-center justify-center">

      <div className="border p-8 rounded w-96">

        <h1 className="text-2xl mb-4">

          Login

        </h1>


        <input

          className="border w-full p-2 mb-4"

          placeholder="Username"

          value={username}

          onChange={(e) =>
            setUsername(e.target.value)
          }
        />


        <input

          type="password"

          className="border w-full p-2 mb-4"

          placeholder="Password"

          value={password}

          onChange={(e) =>
            setPassword(e.target.value)
          }
        />


        <button

          onClick={handleLogin}

          className="bg-black text-white px-4 py-2 w-full"
        >

          Login

        </button>

      </div>

    </div>
  );
}