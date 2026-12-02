import { View, Text, StyleSheet, Button } from "react-native";
import { StackParamList } from "../../App";
import { NativeStackNavigationProp } from "@react-navigation/native-stack";
import { useNavigation } from "@react-navigation/native";
import { useRoute, RouteProp } from "@react-navigation/native";

type RouteUserParams = {
  user: {
    name: string;
  };
};
type UserRouteProps = RouteProp<RouteUserParams, "user">;

export function Profile() {
  const navigation = useNavigation<NativeStackNavigationProp<StackParamList>>();
  const route = useRoute<UserRouteProps>();

  return (
    <View style={styles.container}>
      <Text>Página Perfil!</Text>
      <Text>{route.params.name}</Text>

      <Button title="Voltar" onPress={() => navigation.goBack()} />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: "center",
    justifyContent: "center",
  },
});
