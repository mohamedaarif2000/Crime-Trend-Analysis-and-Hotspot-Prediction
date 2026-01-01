from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

def build_stnn(input_shape):
    model = Sequential()
    model.add(LSTM(128, input_shape=input_shape))
    model.add(Dense(1))
    model.compile(optimizer='adam', loss='mse')
    return model
