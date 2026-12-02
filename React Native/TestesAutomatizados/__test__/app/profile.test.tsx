import { render, fireEvent, waitFor } from "@testing-library/react-native";
import { useNavigation } from "@react-navigation/native";
import { NativeStackNavigationProp } from "@react-navigation/native-stack";
import { StackParamList } from "../../App";
import { Profile } from "../../src/profile";

beforeEach(() => {
  jest.clearAllMocks();
});

describe("Profile Component tests", () => {
  // ========== Teste GoBack navigation ==========
  it("deve navegar para home quando clicar no button de voltar", async () => {
    const { getByText } = await render(<Profile />);

    fireEvent.press(getByText("Voltar"));

    const { goBack } =
      useNavigation<NativeStackNavigationProp<StackParamList>>();

    await waitFor(() => {
      expect(goBack).toHaveBeenCalledTimes(1);
    });
  });

  // ========== Teste dos textos inclusive o recebido por useRoute ==========
  it("deve renderizar os textos", async () => {
    const { getByText } = await render(<Profile />);
    expect(getByText("Página Perfil!")).toBeTruthy();
    expect(getByText("Maurício Lacerda")).toBeTruthy();
  });
});
