import "./App.css";
import {BemVindo, Sobre, Equipe} from './components/component'

// npx prettier --write /home/mauriciolacerdan/Estudos/React/siteestudos/src/App.jsx

function App() {
  return (
    <div>
      <h1>Site Estudos</h1>
      <p>Esse é um site com anotações de estudos</p>

      <BemVindo
        nome="Matheus"
        idade={30}
        facebook="https://facebook.com" /* Enviando propriedades para o component */
      />

      <Equipe nome="Maurício" /* Component importado */ />
    </div>
  );
}

export default App;
