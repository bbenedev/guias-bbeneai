const texto = "05/03/2027";

const cena = new Date(texto);

console.log(cena.toLocaleDateString("es",
  { day: "numeric", month: "long" }));
