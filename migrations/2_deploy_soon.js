const SOON = artifacts.require("SOON");

module.exports = function(deployer, network, accounts) {
  // Constructor parameters from hex data analysis
  const name = "SOON";
  const symbol = "SOON";
  const decimals = 18;
  const totalSupply = web3.utils.toWei('10000000', 'ether'); // 10,000,000 tokens with 18 decimals
  const initialOwner = "0xe72d618f7dc7e8abf89aa5ee31c6d7aba092b43c";

  deployer.deploy(SOON, name, symbol, decimals, totalSupply, initialOwner);
  
  console.log(`Deploying SOON token with:`);
  console.log(`- Name: ${name}`);
  console.log(`- Symbol: ${symbol}`);
  console.log(`- Decimals: ${decimals}`);
  console.log(`- Total Supply: ${totalSupply} (${web3.utils.fromWei(totalSupply, 'ether')} tokens)`);
  console.log(`- Initial Owner: ${initialOwner}`);
};