"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import api from "@/lib/api";
import {
  PieChart,
  Pie,
  Cell,
  Tooltip
} from "recharts";

export default function Dashboard() {

  const router = useRouter();

  const [data, setData] = useState<any>(null);
  const [portfolio, setPortfolio] = useState<any>(null);

  const [ticker, setTicker] = useState("");
  const [quantity, setQuantity] = useState("");

  const [sellTicker, setSellTicker] = useState("");
  const [sellQuantity, setSellQuantity] = useState("");

  const [history, setHistory] = useState<any>(null);
  const [prices, setPrices] = useState<any>(null);

  const [buyLoading, setBuyLoading] = useState(false);

const [sellLoading, setSellLoading] = useState(false);

  useEffect(() => {

  const token = localStorage.getItem(
    "access_token"
  );

  if (!token) {

    router.push("/");

    return;
  }


  fetchPortfolio();

  fetchHoldings();

  fetchHistory();
  fetchPrices();


  const interval = setInterval(() => {

    fetchPortfolio();

    fetchHoldings();

    fetchHistory();
    fetchPrices();

  }, 10000);


  return () => clearInterval(interval);

}, []);


  const fetchPortfolio = async () => {

    try {

      const response = await api.get(
        "/portfolio/analytics/"
      );

      setData(response.data);

    }

    catch (error) {

      console.log(error);
    }
  };
  const fetchHoldings = async () => {

  try {

    const response = await api.get(
      "/portfolio/"
    );

    setPortfolio(response.data);

  }

  catch (error) {

    console.log(error);
  }
};
const fetchHistory = async () => {

  try {

    const response = await api.get(
      "/trade/history/"
    );

    setHistory(response.data);

  }

  catch (error) {

    console.log(error);
  }
};

const fetchPrices = async () => {

  try {

    const aapl = await api.get(
      "/market/price/AAPL/"
    );

    const tsla = await api.get(
      "/market/price/TSLA/"
    );

    const nvda = await api.get(
      "/market/price/NVDA/"
    );


    setPrices({

      AAPL: aapl.data.price,

      TSLA: tsla.data.price,

      NVDA: nvda.data.price
    });

  }

  catch (error) {

    console.log(error);
  }
};


const handleBuy = async () => {

  try {
    setBuyLoading(true);

    await api.post(
      "/trade/buy/",
      {
        ticker,
        quantity: Number(quantity),
      }
    );

    alert("BUY SUCCESS");
setBuyLoading(false);
    fetchPortfolio();

    fetchHoldings();
    fetchHistory();

    setTicker("");

    setQuantity("");

  }

  catch (error) {

    console.log(error);
setBuyLoading(false);
    alert(

  "Buy failed. Check balance or ticker."
);
  }
};
const handleSell = async () => {

  try {
setSellLoading(true);
    await api.post(
      "/trade/sell/",
      {
        ticker: sellTicker,
        quantity: Number(sellQuantity),
      }
    );

    alert("SELL SUCCESS");
setSellLoading(false);
    fetchPortfolio();

    fetchHoldings();

    fetchHistory();

    setSellTicker("");

    setSellQuantity("");

  }

  catch (error: any) {

  console.log(error);

  console.log(
    error.response?.data
  );

  console.log(
    error.response?.status
  );

  alert(

  "Sell failed. Check shares owned."
);
  setSellLoading(false);
}
};

  if (!data || !portfolio || !history || !prices) {
  return <div>Loading...</div>;
}
const chartData = [

  {
    name: "Cash",
    value: Number(data.cash)
  },

  {
    name: "Invested",
    value: Number(
      data.portfolio_value
    )
  }
];

  return (

    <div className="p-10">

      <h1 className="text-4xl font-bold mb-2">

  Paper Trading Platform

</h1>
<button

  onClick={() => {

    localStorage.removeItem(

      "access_token"
    );

    router.push("/");
  }}

  className="bg-red-700 px-4 py-2 rounded mb-6"

>

  Logout

</button>

<p className="text-gray-400 mb-8">

  Live market simulation

</p>


<div className="grid grid-cols-2 gap-4 mb-10">


  <div className="bg-gray-800 p-4 rounded">

    Cash

    <br />

    ${data.cash}

  </div>


  <div className="bg-gray-800 p-4 rounded">

    Portfolio Value

    <br />

    ${data.portfolio_value}

  </div>


  <div className="bg-gray-800 p-4 rounded">

    Unrealized PnL

    <br />

    ${data.unrealized_pnl}

  </div>


  <div className="bg-gray-800 p-4 rounded">

    Total Value

    <br />

    ${data.total_account_value}

  </div>

</div>
<h2 className="text-2xl mt-10 mb-4">

  Portfolio Allocation

</h2>


<PieChart width={400} height={300}>

  <Pie

    data={chartData}

    dataKey="value"

    outerRadius={100}

    label
  >

    <Cell fill="#22c55e" />

    <Cell fill="#3b82f6" />

  </Pie>


  <Tooltip />

</PieChart>
      <h2 className="text-2xl mt-10 mb-4">

  Live Prices

</h2>


<table className="w-full bg-gray-800 rounded">

  <thead>

    <tr>

      <th className="p-3">

        Stock

      </th>

      <th className="p-3">

        Price

      </th>

    </tr>

  </thead>


  <tbody>

    <tr>

      <td className="p-3">

        AAPL

      </td>

      <td className="p-3">

        ${prices.AAPL}

      </td>

    </tr>


    <tr>

      <td className="p-3">

        TSLA

      </td>

      <td className="p-3">

        ${prices.TSLA}

      </td>

    </tr>


    <tr>

      <td className="p-3">

        NVDA

      </td>

      <td className="p-3">

        ${prices.NVDA}

      </td>

    </tr>

  </tbody>

</table>
      <h2 className="text-2xl mt-10 mb-4">

  Your Holdings

</h2>


<table className="w-full bg-gray-800 rounded">

  <thead>

    <tr>

      <th className="p-3">

        Ticker

      </th>

      <th className="p-3">

        Quantity

      </th>

      <th className="p-3">

        Avg Buy Price

      </th>

    </tr>

  </thead>


  <tbody>

    {portfolio.holdings.map(
      (holding: any, index: number) => (

        <tr key={index}>

          <td className="p-3">

            {holding.ticker}

          </td>

          <td className="p-3">

            {holding.quantity}

          </td>

          <td className="p-3">

            ${holding.average_buy_price}

          </td>

        </tr>
      )
    )}

  </tbody>

</table>
<h2 className="text-2xl mt-10 mb-4">

  Buy Stock

</h2>


<input

  className="bg-gray-800 p-2 mr-4 rounded"

  placeholder="Ticker"

  value={ticker}

  onChange={(e) =>
    setTicker(e.target.value)
  }
/>


<input

  className="bg-gray-800 p-2 mr-4 rounded"

  placeholder="Quantity"

  value={quantity}

  onChange={(e) =>
    setQuantity(e.target.value)
  }
/>


<button

  onClick={handleBuy}

  disabled={buyLoading}

  className="bg-green-600 px-4 py-2 rounded"
>

  {buyLoading ?

    "Processing..."

    :

    "Buy"
  }

</button>

<h2 className="text-2xl mt-10 mb-4">

  Sell Stock

</h2>


<input

  className="bg-gray-800 p-2 mr-4 rounded"

  placeholder="Ticker"

  value={sellTicker}

  onChange={(e) =>
    setSellTicker(e.target.value)
  }
/>


<input

  className="bg-gray-800 p-2 mr-4 rounded"

  placeholder="Quantity"

  value={sellQuantity}

  onChange={(e) =>
    setSellQuantity(e.target.value)
  }
/>


<button

  onClick={handleSell}

  disabled={sellLoading}

  className="bg-red-600 px-4 py-2 rounded"
>

  {sellLoading ?

    "Processing..."

    :

    "Sell"
  }

</button>
<h2 className="text-2xl mt-10 mb-4">

  Transaction History

</h2>


<table className="w-full bg-gray-800 rounded">

  <thead>

    <tr>

      <th className="p-3">

        Ticker

      </th>

      <th className="p-3">

        Type

      </th>

      <th className="p-3">

        Quantity

      </th>

      <th className="p-3">

        Price

      </th>

    </tr>

  </thead>


  <tbody>

    {history.results.map(
      (trade: any, index: number) => (

        <tr key={index}>

          <td className="p-3">

            {trade.ticker}

          </td>

          <td className="p-3">

            {trade.order_type}

          </td>

          <td className="p-3">

            {trade.quantity}

          </td>

          <td className="p-3">

            ${trade.execution_price}

          </td>

        </tr>
      )
    )}

  </tbody>

</table>

    </div>
  );
}