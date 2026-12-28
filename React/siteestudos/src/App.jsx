import React, { Component } from "react";
import "./App.css";

// npx prettier --write /home/mauriciolacerdan/Estudos/React/siteestudos/src/App.jsx

// ======== Component / Propriedades ========
const BemVindo = (props) => {
  return (
    <div>
      <hr />
      <br />
      <Sobre
        nome={props.nome}
        idade={props.idade}
        fb={props.facebook} /*Enviando propriedade para o sobre renderizar*/
      />
    </div>
  );
};
// Component secundario responsavel apenas para tratar e renderizar as props recebidas
const Sobre = (props) => {
  return (
    <div>
      <h2>Bem-vindo(a) {props.nome /*Acessando a propriedade nome*/}</h2>
      <h3>Tenho {props.idade} Anos</h3>
      <a href={props.fb}>Facebook </a>
    </div>
  );
};

// ======== Class Component / States / Function ========
// Class Component é uma forma de criar componentes no React utilizando classes do JavaScript. Ele permite gerenciar estados, eventos e o ciclo de vida dos componentes por meio de métodos como render() e setState()
class Equipe extends Component {
  // States(permite mudar condições):
  constructor(props) {
    super(props); //acessando todas as informações do componente principal
    this.state = {
      idade: "29",
      contador: 0,
    };
    this.aumentar = this.aumentar.bind(this); //Permitindo que a function acesse o a state
    this.diminuir = this.diminuir.bind(this);
  }

  // Function que muda o state:
  aumentar() {
    let state = this.state; //Variavel com todos os states
    state.contador += 1; // Pega o contador e adiciona mais 1
    this.setState(state);
  }
  diminuir() {
    let state = this.state; //Variavel com todos os states
    state.contador -= 1; // Pega o contador e diminui 1
    this.setState(state);
  }

  render() {
    return (
      <div>
        <hr />
        <br />
        <p>Olá sou o {this.props.nome}</p>
        <p>Tenho {this.state.idade} anos</p>
        <p>
          <button onClick={this.diminuir}>-</button>
          {this.state.contador}
          <button onClick={this.aumentar}>+</button>
        </p>
      </div>
    );
  }
}

// ======== Function Component ========

function App() {
  return (
    <div>
      <h1>Site Estudos</h1>
      <p>Esse é um site com anotações de estudos</p>
      <BemVindo
        nome="Matheus"
        idade="30"
        facebook="https://google.com" /*Enviando propriedade para o component*/
      />
      <Equipe nome="Maurício" />
    </div>
  );
}

export default App;
