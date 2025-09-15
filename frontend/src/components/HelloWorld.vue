<script setup>
import { ref } from "vue";
import { Pie } from "vue-chartjs";
import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  ArcElement
} from "chart.js";

ChartJS.register(Title, Tooltip, Legend, ArcElement);

// Stato form
const etf = ref(null);
const crypto = ref(null);
const bonds = ref(null);
const stocks = ref(null);
const cash = ref(null);

// Stato chart
const chartData = ref(null);

async function salvaDati() {
  const payload = {
    etf: Number(etf.value),
    crypto: Number(crypto.value),
    bonds: Number(bonds.value),
    stocks: Number(stocks.value),
    cash: Number(cash.value),
  };

  await fetch("http://127.0.0.1:8000/investments", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  await caricaChart();
}

async function caricaChart() {
  const res = await fetch("http://127.0.0.1:8000/chart-data");
  const data = await res.json();

  chartData.value = {
    labels: data.labels,
    datasets: [
      {
        data: data.values,
        backgroundColor: ["#36A2EB", "#FF6384", "#FFCE56", "#4BC0C0", "#9966FF"],
      },
    ],
  };
}
</script>

<template>
  <div class="p-6 max-w-xl mx-auto">
    <h1 class="text-2xl font-bold mb-4">Gestione Portafoglio</h1>

    <!-- Form -->
    <form @submit.prevent="salvaDati" class="form-container">
      <div class="form-group">
        <label for="etf">ETF:</label>
        <input id="etf" name="etf" v-model="etf" type="number" class="input-form" placeholder="Inserisci importo" />
      </div>

      <div class="form-group">
        <label for="crypto">Crypto:</label>
        <input id="crypto" name="crypto" v-model="crypto" type="number" class="input-form"
          placeholder="Inserisci importo" />
      </div>

      <div class="form-group">
        <label for="bonds">Obbligazioni:</label>
        <input id="bonds" name="bonds" v-model="bonds" type="number" class="input-form"
          placeholder="Inserisci importo" />
      </div>

      <div class="form-group">
        <label for="stocks">Azioni:</label>
        <input id="stocks" name="stocks" v-model="stocks" type="number" class="input-form"
          placeholder="Inserisci importo" />
      </div>

      <div class="form-group">
        <label for="cash">Contanti:</label>
        <input id="cash" name="cash" v-model="cash" type="number" class="input-form" placeholder="Inserisci importo" />
      </div>


      <button class="salva-button">Salva</button>
    </form>
    <!-- Grafico -->
    <div v-if="chartData" class="mt-6">
      <Pie :data="chartData" />
    </div>
  </div>
</template>

<style>
body {
  font-family: sans-serif;
  background-color: rgb(18, 9, 34);
  color: white;
}

.form-container {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  border: 2px solid white;
  background-color: rgba(3, 1, 5, 0.336);
  border-radius: 10px;
  padding: 2rem;
}

.form-group {
  display: flex;
  flex-direction: column;
  margin-bottom: 1rem;

}

.form-group label {
  text-align: start;
}

.salva-button {
  background-color: #af4c9e;
  color: white;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: 5px;
  cursor: pointer;
  margin-top: 1rem;
}

.salva-button:hover {
  background-color: #d16cb8;
}

.input-form {
  padding: 0.5rem;
  color: white;
  background-color: #2e1a3f;
  border: 1px solid #ccc;
  border-radius: 5px;
  width: 200px;
  margin-top: 0.5rem;
}

.input-form:hover {
  border-color: #af4c9e;
}

input[type=number]::-webkit-outer-spin-button,
input[type=number]::-webkit-inner-spin-button {
  -webkit-appearance: none;
  margin: 0;
}
</style>







<!--
<template>
  <div class="container">
    <h1 class="title">To-Do List 🚀</h1>

  
    <form @submit.prevent="addTask">
      <input
        v-model="newTask"
        placeholder="Nuova task..."
        class="input"
        required
      />
      <button type="submit" class="btn">Aggiungi</button>
    </form>

   
    <ul class="task-list">
      <li v-for="task in tasks" :key="task.id" class="task">
        <span :class="{ done: task.done }">{{ task.title }}</span>
        <div class="actions">
          <button @click="completeTask(task.id)" :disabled="task.done" class="btn small">
            ✅
          </button>
          <button @click="deleteTask(task.id)" class="btn small danger">
            ❌
          </button>
        </div>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";

const API_URL = "http://127.0.0.1:8000";

const tasks = ref([]);
const newTask = ref("");

// Recupera tutte le task
const fetchTasks = async () => {
  const res = await axios.get(`${API_URL}/tasks`);
  tasks.value = res.data;
};

// Aggiungi nuova task
const addTask = async () => {
  const task = {
    id: Date.now(),
    title: newTask.value,
    done: false,
  };
  await axios.post(`${API_URL}/tasks`, task);
  newTask.value = "";
  fetchTasks();
};

// Segna come completata
const completeTask = async (id) => {
  await axios.put(`${API_URL}/tasks/${id}`);
  fetchTasks();
};

// Cancella task
const deleteTask = async (id) => {
  await axios.delete(`${API_URL}/tasks/${id}`);
  fetchTasks();
};

onMounted(fetchTasks);
</script>

<style>
.container {
  max-width: 600px;
  margin: auto;
  padding: 2rem;
  text-align: center;
  font-family: Arial, sans-serif;
}

.title {
  font-size: 2rem;
  margin-bottom: 1rem;
}

.input {
  padding: 0.5rem;
  width: 70%;
  margin-right: 0.5rem;
}

.btn {
  padding: 0.5rem 1rem;
  cursor: pointer;
  border: none;
  background: #4caf50;
  color: white;
  border-radius: 5px;
}

.btn.small {
  padding: 0.3rem 0.6rem;
  font-size: 0.8rem;
}

.btn.danger {
  background: #f44336;
}

.task-list {
  list-style: none;
  padding: 0;
  margin-top: 1rem;
}

.task {
  display: flex;
  justify-content: space-between;
  background: #f1f1f1;
  margin: 0.5rem 0;
  padding: 0.5rem;
  border-radius: 5px;
}

.task .done {
  text-decoration: line-through;
  color: gray;
}

.actions {
  display: flex;
  gap: 0.5rem;
}
</style>
-->