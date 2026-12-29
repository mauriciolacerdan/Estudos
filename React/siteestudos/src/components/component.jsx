import { Component } from "react";

// npx prettier --write /home/mauriciolacerdan/Estudos/React/siteestudos/src/components/component.jsx

// ----------- Component / Propriedades (Props) -----------
// Componente responsável por receber as props e repassá-las para outro componente
const BemVindo = (props) => {
  return (
    <div>
      <hr />
      <br />
      <Sobre
        nome={props.nome}
        idade={props.idade}
        fb={
          props.facebook
        } /* Repassando as propriedades para o componente Sobre */
      />
    </div>
  );
};
const Sobre = (props) => {
  // Componente responsável por receber, tratar e renderizar as props recebidas
  return (
    <div>
      <h2>Bem-vindo(a) {props.nome /* Acessando a propriedade nome */}</h2>
      <h3>Tenho {props.idade} anos</h3>
      <a href={props.fb}>Facebook</a>
    </div>
  );
};

// ----------- Class Component / States / Events -----------
// Class Component permite criar componentes utilizando classes do JavaScript. Possui recursos como state, setState(), métodos e ciclo de vida do componente.
class Equipe extends Component {
  // De acordo com o ciclo de vida do component primeiro roda o constructor para depois rodar o ComponentDidMount e depois Update

  constructor(props) {
    super(props); // Inicializa a classe Component e disponibiliza as props
    this.state = {
      // State: armazena os dados internos do componente que podem mudar durante sua execução
      idade: 29,
      contador: 0,
    };
    // Vinculando os métodos ao contexto do componente (this)
    this.aumentar = this.aumentar.bind(this);
    this.diminuir = this.diminuir.bind(this);
  }

  /* 
    componentDidMount(){
      setInterval(()=>{ // Vai de acordo com o intervalo
        this.setState({hora: new Date().toLocaleTimeString()})
      }, 1000)
    }
  
    componentDidUpdate(){ // Toda vez que atualiza o contructor executa essa função
      console.log("Atualizou!!!")
    }
  
    shouldComponentUpdate(){ // Retorna true ou false se quer que atualize
    }
    */

  // Funções responsáveis por atualizar o state do componente
  aumentar() {
    this.setState((prevState) => ({
      contador: prevState.contador + 1, // Incrementa o contador em 1
    }));
  }
  diminuir() {
    this.setState((prevState) => ({
      contador: prevState.contador - 1, // Decrementa o contador em 1
    }));
  }

  // Render: método responsável por retornar a interface do componente
  render() {
    return (
      <div>
        <hr />
        <br />
        <p>Olá, sou o {this.props.nome}</p>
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

// ----------- Function Component -----------
// Function Component permite criar componentes utilizando funções JavaScript.
// É a abordagem recomendada atualmente, principalmente com o uso de Hooks.

export { BemVindo, Sobre, Equipe };
