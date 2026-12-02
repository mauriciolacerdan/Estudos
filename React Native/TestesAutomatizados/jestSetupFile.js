export const mockNavigate = jest.fn();
export const mockGoBack = jest.fn();

// Mocks de navegação isolam os componentes dos detalhes do navigator.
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
      },
    }),
  };
});

jest.mock("@react-navigation/native-stack", () => {
  const React = jest.requireActual("react");

  return {
    createNativeStackNavigator: () => ({
      Navigator: ({ children }) => React.Children.toArray(children)[0] ?? null,
      Screen: ({ component: Component }) => React.createElement(Component),
    }),
  };
});
