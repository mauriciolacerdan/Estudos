import { useRoute } from "@react-navigation/native";

export const mockNavigate = jest.fn();
export const mockGoBack = jest.fn();

globalThis.mokedRouteName = "user";

// Configuração Mock do Navigation
jest.mock("@react-navigation/native", () => {
  const actualNav = jest.requireActual("@react-navigation/native");
  return {
    ...actualNav,
    useNavigation: () => ({
      navigate: mockNavigate,
      goBack: mockGoBack,
    }),
    NavigationContainer: ({ children }) => <>{children}</>,
    useRoute: () => ({
      params: {
        name: "Maurício Lacerda",

        /* 
        // Essa é uma forma de melhorar o mock para usar o useRoute com mais parametros. Porem depois tem que passar para as paginas de test
        if(global.mockedRouteName === "profile"){
          return{
            params: {name: "Maurício Lacerda"}
          }
        }
        */
      },
    }),
  };
});

jest.mock("@react-navigation/native-stack", () => {
  return {
    createNativeStackNavigator: () => ({
      Navigator: ({ children }) => <>{children}</>,
      Screen: ({ children }) => <>{children}</>,
    }),
  };
});
