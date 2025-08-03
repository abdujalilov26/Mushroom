from fastapi import FastAPI
import uvicorn
import joblib
from pydantic import BaseModel

mushroom_app = FastAPI()

model = joblib.load('model (1).pkl')
scaler = joblib.load('scaler (1).pkl')

class MushroomSchema(BaseModel):
    cap_shape: str
    cap_surface: str
    cap_color: str
    bruises: str
    odor: str
    gill_attachment: str
    gill_spacing: str
    gill_size: str
    gill_color: str
    stalk_shape: str
    stalk_root: str
    stalk_surface_above_ring: str
    stalk_surface_below_ring: str
    stalk_color_above_ring: str
    stalk_color_below_ring: str
    veil_type: str
    veil_color: str
    ring_number: str
    ring_type: str
    spore_print_color: str
    population: str
    class1: int


@mushroom_app.post('/predict/')
async def predict(mushroom: MushroomSchema):
    print(mushroom)
    mushroom_dict = mushroom.dict()
    _ = mushroom_dict.pop('veil_type')
    print(mushroom_dict)


    new_cap_shape = mushroom_dict.pop('cap_shape')

    cap_shape1_or_0 = [
        1 if new_cap_shape == 'cap-shape_c' else 0,
        1 if new_cap_shape == 'cap-shape_f' else 0,
        1 if new_cap_shape == 'cap-shape_k' else 0,
        1 if new_cap_shape == 'cap-shape_s' else 0,
        1 if new_cap_shape == 'cap-shape_x' else 0,
    ]
    new_cap_surface = mushroom_dict.pop('cap_surface')

    cap_surface1_or_0 = [
        1 if new_cap_surface == 'cap-surface_g' else 0,
        1 if new_cap_surface == 'cap-surface_s' else 0,
        1 if new_cap_surface == 'cap-surface_y' else 0,
    ]

    new_cap_color = mushroom_dict.pop('cap_color')

    cap_color1_or_0 = [
        1 if new_cap_color == 'cap-color_c' else 0,
        1 if new_cap_color == 'cap-color_e' else 0,
        1 if new_cap_color == 'cap-color_g' else 0,
        1 if new_cap_color == 'cap-color_n' else 0,
        1 if new_cap_color == 'cap-color_p' else 0,
        1 if new_cap_color == 'cap-color_r' else 0,
        1 if new_cap_color == 'cap-color_u' else 0,
        1 if new_cap_color == 'cap-color_w' else 0,
        1 if new_cap_color == 'cap-color_y' else 0,
    ]

    new_bruises = mushroom_dict.pop('bruises')

    bruises1_or_0 = [
        1 if new_bruises == 'bruises_t' else 0,
    ]

    new_odor = mushroom_dict.pop('odor')

    odor1_or_0 = [
        1 if new_odor == 'odor_c' else 0,
        1 if new_odor == 'odor_f' else 0,
        1 if new_odor == 'odor_l' else 0,
        1 if new_odor == 'odor_m' else 0,
        1 if new_odor == 'odor_n' else 0,
        1 if new_odor == 'odor_p' else 0,
        1 if new_odor == 'odor_s' else 0,
        1 if new_odor == 'odor_y' else 0,
    ]

    new_gill_attachment = mushroom_dict.pop('gill_attachment')

    gill_attachment1_or_0 = [
        1 if new_gill_attachment == 'gill-attachment_f' else 0,
    ]

    new_gill_spacing = mushroom_dict.pop('gill_spacing')

    gill_spacing1_or_0 = [
        1 if new_gill_spacing == 'gill-spacing_w' else 0,
    ]

    new_gill_size = mushroom_dict.pop('gill_size')

    gill_size1_or_0 = [
        1 if new_gill_size == 'gill-size_n' else 0,
    ]

    new_gill_color = mushroom_dict.pop('gill_color')

    gill_color1_or_0 = [
        1 if new_gill_color == 'gill-color_e' else 0,
        1 if new_gill_color == 'gill-color_g' else 0,
        1 if new_gill_color == 'gill-color_h' else 0,
        1 if new_gill_color == 'gill-color_k' else 0,
        1 if new_gill_color == 'gill-color_n' else 0,
        1 if new_gill_color == 'gill-color_o' else 0,
        1 if new_gill_color == 'gill-color_p' else 0,
        1 if new_gill_color == 'gill-color_r' else 0,
        1 if new_gill_color == 'gill-color_u' else 0,
        1 if new_gill_color == 'gill-color_w' else 0,
        1 if new_gill_color == 'gill-color_y' else 0,
    ]

    new_stalk_shape = mushroom_dict.pop('stalk_shape')

    stalk_shape1_or_0 = [
        1 if new_stalk_shape == 'stalk-shape_t' else 0,
    ]

    new_stalk_root = mushroom_dict.pop('stalk_root')




    stalk_root1_or_0 = [
        1 if new_stalk_root == 'stalk-root_c' else 0,
        1 if new_stalk_root == 'stalk-root_e' else 0,
        1 if new_stalk_root == 'stalk-root_r' else 0,
    ]

    new_stalk_surface_above_ring = mushroom_dict.pop('stalk_surface_above_ring')

    stalk_surface_above_ring1_or_0 = [
        1 if new_stalk_surface_above_ring == 'stalk-surface-above-ring_k' else 0,
        1 if new_stalk_surface_above_ring == 'stalk-surface-above-ring_s' else 0,
        1 if new_stalk_surface_above_ring == 'stalk-surface-above-ring_y' else 0,
    ]

    new_stalk_surface_below_ring = mushroom_dict.pop('stalk_surface_below_ring')

    stalk_surface_below_ring1_or_0 = [
        1 if new_stalk_surface_below_ring == 'stalk-surface-below-ring_k' else 0,
        1 if new_stalk_surface_below_ring == 'stalk-surface-below-ring_s' else 0,
        1 if new_stalk_surface_below_ring == 'stalk-surface-below-ring_y' else 0,
    ]

    new_stalk_color_above_ring = mushroom_dict.pop('stalk_color_above_ring')

    stalk_color_above_ring1_or_0 = [
        1 if new_stalk_color_above_ring == 'stalk-color-above-ring_c' else 0,
        1 if new_stalk_color_above_ring == 'stalk-color-above-ring_e' else 0,
        1 if new_stalk_color_above_ring == 'stalk-color-above-ring_g' else 0,
        1 if new_stalk_color_above_ring == 'stalk-color-above-ring_n' else 0,
        1 if new_stalk_color_above_ring == 'stalk-color-above-ring_o' else 0,
        1 if new_stalk_color_above_ring == 'stalk-color-above-ring_p' else 0,
        1 if new_stalk_color_above_ring == 'stalk-color-above-ring_w' else 0,
        1 if new_stalk_color_above_ring == 'stalk-color-above-ring_y' else 0,
    ]

    new_stalk_color_below_ring = mushroom_dict.pop('stalk_color_below_ring')

    stalk_color_below_ring1_or_0 = [
        1 if new_stalk_color_below_ring == 'stalk-color-below-ring_c' else 0,
        1 if new_stalk_color_below_ring == 'stalk-color-below-ring_e' else 0,
        1 if new_stalk_color_below_ring == 'stalk-color-below-ring_g' else 0,
        1 if new_stalk_color_below_ring == 'stalk-color-below-ring_n' else 0,
        1 if new_stalk_color_below_ring == 'stalk-color-below-ring_o' else 0,
        1 if new_stalk_color_below_ring == 'stalk-color-below-ring_p' else 0,
        1 if new_stalk_color_below_ring == 'stalk-color-below-ring_w' else 0,
        1 if new_stalk_color_below_ring == 'stalk-color-below-ring_y' else 0,
    ]

    new_veil_color = mushroom_dict.pop('veil_color')

    veil_color1_or_0 = [
        1 if new_veil_color == 'veil-color_o' else 0,
        1 if new_veil_color == 'veil-color_w' else 0,
        1 if new_veil_color == 'veil-color_y' else 0,
    ]

    new_ring_number = mushroom_dict.pop('ring_number')

    ring_number1_or_0 = [
        1 if new_ring_number == 'ring-number_o' else 0,
        1 if new_ring_number == 'ring-number_t' else 0,
    ]

    new_ring_type = mushroom_dict.pop('ring_type')

    ring_type1_or_0 = [
        1 if new_ring_type == 'ring-type_f' else 0,
        1 if new_ring_type == 'ring-type_l' else 0,
        1 if new_ring_type == 'ring-type_n' else 0,
        1 if new_ring_type == 'ring-type_p' else 0,
    ]

    new_spore_print_color = mushroom_dict.pop('spore_print_color')

    spore_print_color1_or_0 = [
        1 if new_spore_print_color == 'spore-print-color_h' else 0,
        1 if new_spore_print_color == 'spore-print-color_k' else 0,
        1 if new_spore_print_color == 'spore-print-color_n' else 0,
        1 if new_spore_print_color == 'spore-print-color_o' else 0,
        1 if new_spore_print_color == 'spore-print-color_r' else 0,
        1 if new_spore_print_color == 'spore-print-color_u' else 0,
        1 if new_spore_print_color == 'spore-print-color_w' else 0,
        1 if new_spore_print_color == 'spore-print-color_y' else 0,
    ]

    new_population = mushroom_dict.pop('population')




    population1_or_0 = [
        1 if new_population == 'population_c' else 0,
        1 if new_population == 'population_n' else 0,
        1 if new_population == 'population_s' else 0,
        1 if new_population == 'population_v' else 0,
        1 if new_population == 'population_y' else 0,
    ]

    features = list(mushroom_dict.values()) + (population1_or_0 + spore_print_color1_or_0 + ring_type1_or_0 + ring_number1_or_0
                                               + veil_color1_or_0 + stalk_color_below_ring1_or_0 + stalk_color_above_ring1_or_0
                                               + stalk_surface_below_ring1_or_0 + stalk_surface_above_ring1_or_0 + stalk_root1_or_0
                                               + stalk_shape1_or_0 + gill_color1_or_0 + gill_size1_or_0 + gill_spacing1_or_0
                                               + gill_attachment1_or_0 + odor1_or_0 + bruises1_or_0 + cap_color1_or_0
                                               + cap_surface1_or_0 + cap_shape1_or_0)
    print(features)

    scaled = scaler.transform([features])
    print(model.predict(scaled))
    print(model.predict(scaled)[0])
    pred = model.predict(scaled)[0]
    print(model.predict_proba(scaled))
    print(model.predict_proba(scaled)[0][1])

    prob = model.predict_proba(scaled)[0][1]

    return {"approved": pred, "probability": round(prob, 2)}




if __name__ == '__main__':
    uvicorn.run(mushroom_app, host="127.0.0.1", port=8000)

