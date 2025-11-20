/*********************************************
 * OPL 22.1.1.0 Model
 * Author: amand
 * Creation Date: 22/10/2024 at 15:39:24
 *********************************************/
//Definir e caracterizar as entidades 

//número de nós:
int nN=50;
range n=1..nN;

//Dados sobre as entidades 

//origem y destino: 
int o=...;   //origem
int d=...;  //destino 

//Correspondencia nós -nós : MATRIZ DE INCIDENCIA 
int rede[n][n] =...;

//declarar variaveis 
dvar boolean x[n][n];

//introduzir o modelo 
minimize
   sum(i in n,j in n :rede[i][j]==1 )x[i][j];
subject to{
  			//origem 
  			sum(i in n :rede [o][i]==1)x[o][i]==1;
  			
			//nós transfega 
			forall(i in n:i!=o && i!=d)
			  
			sum(j in n: j!=d && rede[j][i]==1)x[j][i] 
		   -sum(j in n: j!=o && rede[i][j]==1)x[i][j] ==0;
			
			//destino 
			sum(i in n :rede [i][d]==1)x[i][d]==1;
  			
}