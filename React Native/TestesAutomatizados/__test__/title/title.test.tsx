import { render } from "@testing-library/react-native";
import { Title } from "../../src/Title";

describe("Tests Title component", () => {
  it("should render title correctly", async () => {
    const { getByText } = await render(<Title title="Sujeito" />);

    expect(getByText("Sujeito")).toBeTruthy(); // Espero que pegando pelo getByText tenha um texto chamado Sujeito e seja verdadeiro(toBeTruthy)
  });

  it("should check style", async () => {
    const { getByText } = await render(<Title title="Sujeito" />);

    const titleElement = getByText("Sujeito");

    // Verificando se no titleElement tem os styles passados
    expect(titleElement.props.style).toMatchObject({
      fontSize: 30,
      color: "red",
      marginBottom: 20,
    });
  });
});
