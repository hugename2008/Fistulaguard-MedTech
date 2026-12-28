module saturation (
    input  wire signed [23:0] data_in,
    output reg  signed [15:0] data_out
);

    always @(*) begin
        if (data_in > 24'sd32767)
            data_out = 16'sd32767;
        else if (data_in < -24'sd32768)
            data_out = -16'sd32768;
        else
            data_out = data_in[15:0];
    end

endmodule
