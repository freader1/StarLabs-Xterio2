require('dotenv').config();

const HDWalletProvider = require('@truffle/hdwallet-provider');

module.exports = {
  networks: {
    development: {
      host: "127.0.0.1",
      port: 7545,
      network_id: "*"
    },
    base: {
      provider: () => new HDWalletProvider(
        process.env.PRIVATE_KEY || 'YOUR_PRIVATE_KEY_HERE',
        process.env.BASE_RPC_URL || 'https://mainnet.base.org'
      ),
      network_id: 8453,
      gas: 6000000,
      gasPrice: 10000000000, // 10 gwei
      confirmations: 2,
      timeoutBlocks: 200,
      skipDryRun: true
    }
  },
  
  compilers: {
    solc: {
      version: "^0.8.0",
      settings: {
        optimizer: {
          enabled: false,
          runs: 200
        },
        evmVersion: "istanbul"
      }
    }
  },
  
  plugins: [
    'truffle-plugin-verify'
  ],
  
  api_keys: {
    basescan: process.env.BASESCAN_API_KEY || 'YOUR_BASESCAN_API_KEY'
  }
};