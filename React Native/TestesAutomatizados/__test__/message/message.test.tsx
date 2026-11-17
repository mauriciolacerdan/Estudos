import { render, screen, fireEvent, act } from "@testing-library/react-native";
import { Message } from "../../src/Message";

// Testes da tela message
describe("Component Message", () => {
  it("should render text message", () => {
    render(<Message />);
    expect(screen.getByTestId("message").props.children).toBe("Aguardando..."); //Verifica se a mensagem inicial é Aguardando...
  });

  it("should change message on click button", async () => {
    jest.useFakeTimers(); //Como esta usando timeout la na tela precisa criar esse fake timeout para rodar e fazer o teste corretamente
    render(<Message />);
    expect(screen.getByTestId("message").props.children).toBe("Aguardando...");

    // Por conta do timer precisa fazer dessa forma, para bater o tempo:
    act(() => {
      jest.runAllTimers();
      fireEvent.press(screen.getByText("Acessar"))// Faz a ação de clicar no button
    })

    //expect(screen.getByTestId("message").props.children).toBe("Bem vindo Matheus") // depois do clique espera que a mensagem seja "Bem vindo Matheus"

    const text = await screen.findByText("Bem vindo Matheus"); // dessa forma é uma promisse que espera o texto mudar usando async/await e findByText
    expect(text.props.children).toBe("Bem vindo Matheus");
  });
});
